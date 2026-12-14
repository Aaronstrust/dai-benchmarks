#!/usr/bin/env python3
"""Verify the Damnit AI benchmark receipts.

What this script does:
  1. Hashes every file in receipts/ and compares it with SHA256SUMS.txt.
  2. Parses every receipt and checks that the numbers sit inside the declared
     hardware envelope (for example: measured HBM read <= theoretical peak).
  3. Recomputes every ratio that a receipt publishes as a pair.
  4. Optionally runs a portable timing probe on the machine that runs it, so an
     auditor can compare local baseline numbers with ours.

This script contains no kernel source, no weight data and no vendor code.
It uses the Python standard library only.

Usage:
  python3 verify_receipts.py                 # hashes, envelopes, ratios
  python3 verify_receipts.py --probe         # also time a local memcpy probe
  python3 verify_receipts.py --json          # machine readable result
"""

import argparse
import hashlib
import json
import os
import platform
import re
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
RECEIPTS = os.path.join(HERE, "receipts")
SUMS = os.path.join(HERE, "SHA256SUMS.txt")

A100_HBM_THEORETICAL_GBPS = 1935.36   # 5120-bit bus at 1512 MHz, the receipt states it
A100_FP16_PEAK_TFLOPS = 312.0         # dense Tensor Core, no sparsity
A100_HBM_GIB = 80.0

FAIL = []
NOTE = []


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def read_sums():
    want = {}
    with open(SUMS, "r", encoding="utf-8") as fh:
        for line in fh:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            parts = line.split()
            if len(parts) >= 2:
                want[os.path.basename(parts[-1].lstrip("*"))] = parts[0].lower()
    return want


def check_hashes():
    want = read_sums()
    found = sorted(f for f in os.listdir(RECEIPTS) if f.endswith(".json"))
    rows = []
    for name in found:
        got = sha256(os.path.join(RECEIPTS, name))
        ok = want.get(name) == got
        rows.append({"file": name, "sha256": got, "match": ok,
                     "listed": name in want})
        if not ok:
            FAIL.append("%s: hash mismatch or not listed in SHA256SUMS.txt" % name)
    for name in sorted(set(want) - set(found)):
        FAIL.append("%s: listed in SHA256SUMS.txt but missing from receipts/" % name)
    return rows


def envelope(rec):
    """Return (checks, name) for one receipt. Each check is (label, ok, detail)."""
    out = []
    rid = rec.get("record_id") or rec.get("record") or "unnamed"

    # 1. HBM read must not exceed the stated theoretical peak.
    hbm = rec.get("hbm2e", {})
    if "read_only_gbps" in hbm:
        peak = rec.get("device", {}).get("theoretical_hbm_gbps", A100_HBM_THEORETICAL_GBPS)
        got = hbm["read_only_gbps"]
        pct = 100.0 * got / peak
        out.append(("HBM2e read within peak", got <= peak,
                    "%.2f GB/s of %.2f GB/s = %.1f%%" % (got, peak, pct)))
        out.append(("HBM2e read above 90% of peak", pct >= 90.0,
                    "%.1f%% of theoretical" % pct))

    # 2. Host-to-device must not exceed PCIe Gen4 x16 (~31.5 GB/s usable ceiling).
    h2d = rec.get("host_to_device", {}).get("pingpulse_gbps")
    if isinstance(h2d, dict):
        h2d = h2d.get("median")
    if h2d:
        out.append(("PCIe host-to-device within Gen4 x16", h2d <= 31.5,
                    "%.3f GB/s median" % h2d))

    # 3. Tensor Core figure must stay under the fp16 dense peak.
    gemm = rec.get("gemm", {})
    if "dai_au1_tc_gflops" in gemm:
        tf = gemm["dai_au1_tc_gflops"] / 1000.0
        out.append(("Tensor Core within fp16 peak", tf <= A100_FP16_PEAK_TFLOPS,
                    "%.2f TFLOPS of %.0f TFLOPS peak (%.1f%%)"
                    % (tf, A100_FP16_PEAK_TFLOPS, 100.0 * tf / A100_FP16_PEAK_TFLOPS)))

    # 4. Coalesced arena throughput must stay under the same HBM ceiling.
    wa = rec.get("weight_access", {})
    if "throughput_gbps" in wa:
        out.append(("Arena read within HBM peak",
                    wa["throughput_gbps"] <= A100_HBM_THEORETICAL_GBPS,
                    "%.2f GB/s" % wa["throughput_gbps"]))

    # 5. Every declared GPU must fit the stated 80 GiB envelope.
    dev = rec.get("device", {})
    if "memory_total_bytes" in dev:
        gib = dev["memory_total_bytes"] / float(1 << 30)
        out.append(("Device memory envelope", abs(gib - A100_HBM_GIB) < 1.0,
                    "%.2f GiB of a nominal %.0f GiB card" % (gib, A100_HBM_GIB)))

    # 6. Recompute every published ratio from its pair.
    for key, pair in (rec.get("paired_metrics") or {}).items():
        if not isinstance(pair, dict):
            continue
        base = pair.get("baseline_tokens_per_second") or pair.get("baseline_gbps") \
            or pair.get("baseline_ns_per_weight") or pair.get("baseline_wall_clock_s")
        opt = pair.get("optimized_tokens_per_second") or pair.get("optimized_gbps") \
            or pair.get("optimized_ns_per_weight") or pair.get("optimized_wall_clock_s")
        claim = pair.get("speedup_x")
        if not base or not opt or not claim:
            continue
        # Lower is better for a latency or a wall-clock pair, so the speedup is
        # baseline divided by optimized. For a throughput pair it is the reverse.
        if any(word in key for word in ("latency", "wall_clock", "_ms", "seconds")):
            calc = base / opt
        else:
            calc = opt / base
        out.append(("Ratio recomputed: %s" % key,
                    abs(calc - claim) <= max(0.02, 0.02 * claim),
                    "claim %.3f, recomputed %.3f" % (claim, calc)))

    # 7. Quality rows must be consistent: passed <= total, percent matches.
    q = rec.get("quality") or {}
    if q.get("passed") is not None and q.get("total"):
        pct = 100.0 * q["passed"] / q["total"]
        out.append(("Score consistent", q["passed"] <= q["total"]
                    and abs(pct - q.get("accuracy_pct", pct)) < 0.15,
                    "%d/%d = %.1f%%" % (q["passed"], q["total"], pct)))

    return rid, out


def probe():
    """A portable baseline probe: the same job on the machine that runs it."""
    size = 256 << 20
    src = bytearray(size)
    dst = bytearray(size)
    best = None
    for _ in range(3):
        t0 = time.perf_counter()
        dst[:] = src
        dt = time.perf_counter() - t0
        gbps = (size * 2) / dt / 1e9
        best = gbps if best is None else max(best, gbps)
    return {
        "host": platform.node(),
        "cpu": platform.processor() or platform.machine(),
        "copy_gbps": round(best, 2),
        "bytes_each_way": size,
        "note": "Single-threaded host memory copy. This is a local baseline, not a GPU figure.",
    }


def main():
    ap = argparse.ArgumentParser(description="Verify Damnit AI benchmark receipts.")
    ap.add_argument("--probe", action="store_true", help="also run the local timing probe")
    ap.add_argument("--json", action="store_true", help="print JSON instead of a table")
    args = ap.parse_args()

    rows = check_hashes()
    report = {"hashes": rows, "envelopes": {}, "probe": None, "failures": FAIL}

    for name in sorted(os.listdir(RECEIPTS)):
        if not name.endswith(".json"):
            continue
        with open(os.path.join(RECEIPTS, name), "r", encoding="utf-8") as fh:
            rec = json.load(fh)
        rid, checks = envelope(rec)
        report["envelopes"][name] = [{"check": c, "ok": ok, "detail": d}
                                     for c, ok, d in checks]
        for c, ok, d in checks:
            if not ok:
                FAIL.append("%s: %s (%s)" % (name, c, d))

    if args.probe:
        report["probe"] = probe()
    report["failures"] = FAIL

    if args.json:
        print(json.dumps(report, indent=2))
    else:
        print("Receipt hash check")
        for r in rows:
            print("  %-46s %s  %s" % (r["file"], r["sha256"][:16] + "...",
                                      "MATCH" if r["match"] else "MISMATCH"))
        print("\nHardware envelope and ratio check")
        for name, checks in report["envelopes"].items():
            for c in checks:
                print("  %-46s %-34s %-4s %s"
                      % (name, c["check"], "OK" if c["ok"] else "FAIL", c["detail"]))
        if report["probe"]:
            p = report["probe"]
            print("\nLocal probe")
            print("  host %s | cpu %s | copy %.2f GB/s" % (p["host"], p["cpu"], p["copy_gbps"]))
            print("  %s" % p["note"])
        print("\nRESULT: %s" % ("PASS - every receipt matches and every figure fits its envelope"
                                if not FAIL else "FAIL - %d problem(s)" % len(FAIL)))
        for f in FAIL:
            print("  - %s" % f)

    return 0 if not FAIL else 1


if __name__ == "__main__":
    sys.exit(main())
