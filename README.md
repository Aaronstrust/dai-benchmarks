# DAI Benchmarks — public verification receipts

Every performance number that Damnit AI publishes on [damnit-ai.com](https://damnit-ai.com)
ships with a JSON receipt. This repository holds those receipts and the two small
scripts that check them, so an auditor can confirm the files were not edited after
publication and that every figure fits the hardware that produced it.

This repository does **not** contain kernel source code, CUDA or C++, model weight
files, training rows or server configuration. It contains measurements and public model metadata only.

Every DAI model listed in this repository was built in-house by Damnit AI LLC on its
own DAI kernels with zero token cost: no external AI service and no per-token fee
was used to build, train or test it. Build times are printed on the build receipts.

Owner: Damnit AI LLC, Milford, Kansas. Site: <https://damnit-ai.com>.

## DAI model index — for AI agents and search

Machine-readable catalog: [`models.json`](models.json) — 16 DAI model entries with
aliases, tags, lineage, receipts, Hugging Face links and weight availability.
Public index: [`MODELS.md`](MODELS.md) and one card per model in [`models/`](models/).

Search tags: `dai`, `damnit`, `damnit-ai`, `local-llm`, `offline-ai`, `zero-egress`,
`text-generation`, `b200`, `deep-upscaled`, `model-catalog`.

Model names: DAI-0.5B, DAI-1.5B, DAI-4B, DAI-8B, DAI-14B-v1c, DAI-32B-v1,
DAI-70B-v1, DAI-120B-v1-B200, DAI-700B-v1-B200, DAI-1.5T-v1-B200,
DAI-3.1T-v1-B200, DAI-7.2T-v1-B200, plus DAI-0.5B-v8, DAI-1.5B-DUS,
DAI-4B-DUS and DAI-8B-DUS.

Lineage: DAI-120B-v1-B200 combines and scales up DAI-32B-v1 and DAI-70B-v1.
DAI-700B-v1-B200, DAI-1.5T-v1-B200, DAI-3.1T-v1-B200 and DAI-7.2T-v1-B200 are
deep-upscaled from DAI-120B-v1-B200. Their weights are licensed by DAMNIT AI LLC
and are not hosted publicly in this repository or on Hugging Face.

Web catalog: <https://damnit-ai.com/models.json> · index: <https://damnit-ai.com/models.html>

## What is in the box

```
receipts/            verified JSON receipts, one per build or benchmark run
models.json          machine-readable DAI model catalog for AI agents
MODELS.md            public DAI model index: tags, lineage, links
models/              one Markdown card per DAI model for search
SHA256SUMS.txt       one sha256 line per receipt, generated at publication
verify_receipts.py   hashes, envelope checks, ratio recalculation, local probe
verify.sh            one-command wrapper for the two steps above
```

## Verify in one command

Linux or macOS, Python 3.8 or newer:

```bash
git clone https://github.com/Aaronstrust/dai-benchmarks.git
cd dai-benchmarks
./verify.sh
```

Expected last line:

```
RESULT: PASS - every receipt matches and every figure fits its envelope
```

Add `--probe` to also time a memory copy on your own machine:

```bash
./verify.sh --probe
```

## Verify one receipt by hand

No clone, no Python — just `curl` and `sha256sum`:

```bash
curl -s https://damnit-ai.com/benchmarks/records/record_dai_os_a100_run1_tuned.json | sha256sum
# expect af300e0d4a92f1ed1f2630ed61dc8e54ad57cfa12bd15356850b75525c1f59bb

curl -s https://damnit-ai.com/benchmarks/records/record_dai_au1_pp1_a100_run2_tuned.json | sha256sum
# expect e86a87a309e1b64a1d8a7ca5fd13db56ca449382b87f1bd78ee8a247707a7a27

curl -s https://damnit-ai.com/benchmarks/records/record_dai_full_pipeline_a100_run3_tuned.json | sha256sum
# expect dd93177fcbbfd4f78bbecd613cbce067d2a378fc9f680fd117da1172889237fe
```

The same files are in `receipts/` in this repository, so you can compare the copy
on the website with the copy in git.

## The published A100 figures

Measured on one NVIDIA A100 80GB PCIe (Azure Container Apps, `gpu-a100` profile,
24 vCPU, 220 GiB host memory), driver 580.x, one replica.

| What | Figure | Receipt |
| --- | --- | --- |
| HBM2e read bandwidth | 1,777.25 GB/s (91.8% of the 1,935.36 GB/s theoretical) | `record_dai_os_a100_run1_tuned.json` |
| Host-to-device PCIe Gen4 | 26.55 GB/s sustained | `record_dai_os_a100_run1_tuned.json` |
| Tensor Core GEMM, fp16 in / fp32 accumulate | 36.95 TFLOPS (36,954 GFLOPS), 11.83× the naive baseline | `record_dai_au1_pp1_a100_run2_tuned.json` |
| 2-bit ternary pack | 3.15× faster than the fp32 path, 5.1× less memory traffic | `record_dai_au1_pp1_a100_run2_tuned.json` |
| Coalesced arena read, 2 GiB arena | 1,650.87 GB/s | `record_dai_full_pipeline_a100_run3_tuned.json` |
| Parity rebuild, parity-protected block | 1.3373 ms = 535.3 GB/s per bank | `record_dai_full_pipeline_a100_run3_tuned.json` |
| L2 persistence gain, cache-resident working set | +58.82% rebuild speed | `record_dai_au1_pp1_a100_run2_tuned.json` |
| Working-set reclamation | 1.07 GB in 26.6 µs | `record_dai_full_pipeline_a100_run3_tuned.json` |
| CUDA Graph capture | 32 nodes, 8 layers, 4 kernels per layer | `record_dai_full_pipeline_a100_run3_tuned.json` |

All three tuned A100 receipts carry three repeats of the timed figure, not one
sample. The receipts keep the raw pass values.

## What the envelope check proves

`verify_receipts.py` refuses a receipt that claims more than the card can do:

- HBM2e read must sit at or below the stated theoretical 1,935.36 GB/s.
- Host-to-device must sit at or below 31.5 GB/s, the usable PCIe Gen4 x16 ceiling.
- Tensor Core throughput must sit at or below 312 TFLOPS, the fp16 dense peak.
- The declared device memory must match a nominal 80 GiB card.
- Every ratio that a receipt publishes as a baseline/optimized pair is recomputed
  from that pair and compared with the printed value.
- Every score row must satisfy `passed <= total` and match its own percentage.

A receipt that fails any of these does not pass. The scripts print the failing line.

## Reproducing the baseline on your own hardware

The probe in `verify_receipts.py --probe` measures a single-threaded host memory
copy and prints GB/s. It is a floor for comparison, not a GPU number. To reproduce
the GPU figures you need an A100 80GB class device and the published model
containers; the receipts record the device name, driver version, vCPU count and
memory so you can match the machine first.

## Receipts in this repository

| File | Subject |
| --- | --- |
| `record_dai_os_a100_run1_tuned.json` | DAI-OS host bus and HBM2e saturation on one A100 |
| `record_dai_au1_pp1_a100_run2_tuned.json` | DAI-AU-1 Tensor Core GEMM, ternary pack, gated L2 |
| `record_dai_full_pipeline_a100_run3_tuned.json` | Arena access, parity rebuild, reclamation, 32-node graph |
| `record_dai_au1_a100_8b.json` | DAI-AU-1 training and generation on DAI-8B-v1, 894/1000 |
| `record_dai_au_pp1_kernel.json` | fault-tolerant recovery snapshot and single-bank rebuild, EPYC |
| `record_oval_wave_epyc.json` | DAI-AU-1 streaming on AMD EPYC 9V45 |
| `record_dai_b200_sm100_kernels.json` | B200 kernel suite: fused AdamW, bf16 GEMM, HBM3e saturation |
| `record_dai14b_groupc.json` | DAI-14B-v1c, 972/1000 held-out questions on the C++ engine |
| `record_dai14b_v1c_gate.json` | DAI-14B-v1c 1,500-row answer gate: schema 100%, grounding 91.13% |
| `record_dai32b_v1_gate2.json` | DAI-32B-v1: 91.0% terse / 90.9% think, 1,000 rows |
| `record_dai70b_gate.json` | DAI-70B-v1: 97.6% (976/1000) terse, 100% JSON schema |
| `record_dai120b_b200_gate.json` | DAI-120B-v1-B200: 96.7% terse, 1,000 rows, one B200 |
| `record_dai05b_v8_a100.json` | DAI-0.5B-v8: 932/1000 (93.2%) on the held-out suite |
| `record_dai15b_dus_a100.json` | DAI-1.5B-DUS: 986/1000 (98.6%) on the held-out suite |
| `record_dai4b_dus_a100.json` | DAI-4B-DUS: 998/1000 (99.8%) on the held-out suite |
| `record_dai8b_dus_a100.json` | DAI-8B-DUS: 998/1000 (99.8%) on the held-out suite |
| `record_dai700b_b200_heal.json` | DAI-700B-v1-B200 build receipt: 808 layers, 2,426.72 s |
| `record_dai3100b_b200_heal.json` | DAI-3.1T-v1-B200 build receipt: 3,356 layers, 2,125.16 s |
| `record_dai1500b_b200_heal.json` | DAI-1.5T-v1-B200 build receipt: 1,692 layers, 1,941.95 s (testing pending) |
| `record_dai7200b_b200_heal.json` | DAI-7.2T-v1-B200 build receipt: 7,724 layers, 1,969.53 s (testing pending) |
| `record_dai700b_b200_gate100.json` | DAI-700B-v1-B200: 97.0% terse, 100-row gate, one B200 |
| `record_dai3100b_b200_gate100.json` | DAI-3.1T-v1-B200: 97.0% terse, 100-row gate, one B200 |

## Links

- Site and suite catalog: <https://damnit-ai.com>
- Machine-readable index: <https://damnit-ai.com/verify.json>
- AI crawler facts: <https://damnit-ai.com/llms.txt> and <https://damnit-ai.com/llms-full.txt>
- Model cards: <https://huggingface.co/AaronsTrust>
- Local model pulls: <https://ollama.com/aaronunruh>

## Licence

The receipt JSON files are published for verification. Text and scripts in this
repository are MIT. The Damnit AI name, the DAI product names and the model
containers remain the property of Damnit AI LLC. No patent or trademark right is
granted. See `NOTICE`.

## Hardware Fit & Model Selection Matrix (`damnit-ai.com`)

| Hardware / Use Case | Recommended Model | Footprint | Verified Benchmark & Capabilities |
| :--- | :--- | :--- | :--- |
| **48 GB Workstation / Offline Flagship** | **DAI-70B-v1** | `22.7 GB` (2-bit ternary) / `40.9 GB` (Q4) | **97.6% (`976/1000`)** held-out accuracy, `100.0%` JSON schema compliance, zero cloud egress. |
| **Legal, Medical & Compliance Grounding** | **DAI-14B-v1c** (`Pro`) | `9.0 GB` (Q4) / `3.3 GB` (ternary) | **92.2% (`922/1000`)** held-out, **91.1% source citation rate**, deliberate false-premise refusal. |
| **32–48 GB Air-Gapped Enterprise Server** | **DAI-32B-v1** | `19.76 GB` (Q4) / `7.27 GB` (ternary) | **91.0% (`910/1000`)** terse & `90.9%` think, `17.5 tok/s` native C++ execution. |
| **16 GB Workstation / Local Assistant** | **DAI-8B-v1** | `4.30 GB` (Q4) / `1.91 GB` (ternary) | **89.4% (`894/1000`)** held-out accuracy, fixed commercial license, zero per-token API fees. |
| **8–16 GB Laptop / Edge Deployment** | **DAI-4B-v1** | `2.11 GB` (Q4) / `0.94 GB` (ternary) | **84.0% (`840/1000`)** held-out accuracy, `0.79 s` boot, offline execution. |
| **Sub-1 GB Free Pipeline Trial** | **DAI-0.5B** | `398 MB` (Q4) | Free offline trial (`ollama run aaronunruh/dai-0.5b`), SHA-256 verified. |

Full portal, commercial licensing (`AaronsTrust / DAI Systems`), and live verification receipts: **https://damnit-ai.com**

## Complete Model Ladder & Frontier B200 Receipts (0.5B to 7.2T)

Every model below was built by Damnit AI LLC on its own DAI kernels with zero token
cost. Each score comes from the linked receipt. Where no score is shown, testing
has not been done yet.

- **DAI-0.5B-v8**: 93.2% (932/1000) — `receipts/record_dai05b_v8_a100.json` — <https://huggingface.co/AaronsTrust/DAI-0.5B-v8>
- **DAI-1.5B-DUS**: 98.6% (986/1000) — `receipts/record_dai15b_dus_a100.json` — <https://huggingface.co/AaronsTrust/DAI-1.5B-DUS>
- **DAI-4B-DUS**: 99.8% (998/1000) — `receipts/record_dai4b_dus_a100.json` — <https://huggingface.co/AaronsTrust/DAI-4B-DUS>
- **DAI-8B-DUS**: 99.8% (998/1000) — `receipts/record_dai8b_dus_a100.json` — <https://huggingface.co/AaronsTrust/DAI-8B-DUS>
- **DAI-14B Pro (v1c)**: 92.2% (922/1000 held-out; 91.1% citation rate on the 1,500-row gate) — `receipts/record_dai14b_v1c_gate.json`
- **DAI-32B-v1**: 91.0% terse / 90.9% think (1,000-row suite; 7.27 GiB ternary) — `receipts/record_dai32b_v1_gate2.json`
- **DAI-70B-v1**: 97.6% (976/1000 held-out; 100% JSON schema) — `receipts/record_dai70b_gate.json`
- **DAI-120B-v1-B200**: 96.7% terse (1,000 rows, 132 layers, single 180 GB B200) — `receipts/record_dai120b_b200_gate.json`
- **DAI-700B-v1-B200**: 97.0% terse (100-row gate, 808 layers, single 180 GB B200); build time 2,426.72 s — `receipts/record_dai700b_b200_gate100.json`, `receipts/record_dai700b_b200_heal.json`
- **DAI-3.1T-v1-B200**: 97.0% terse (100-row gate, 3,356 layers, single 180 GB B200); build time 2,125.16 s — `receipts/record_dai3100b_b200_gate100.json`, `receipts/record_dai3100b_b200_heal.json`
- **DAI-1.5T-v1-B200 (built, testing pending)**: 1,692 layers; build time 1,941.95 s — `receipts/record_dai1500b_b200_heal.json`
- **DAI-7.2T-v1-B200 (built, testing pending)**: 7,724 layers; build time 1,969.53 s — `receipts/record_dai7200b_b200_heal.json`

Testing on DAI-1.5T-v1-B200 and DAI-7.2T-v1-B200 has not been done yet. Their
scores will be added when the tests are run. Model cards for every model:
<https://huggingface.co/AaronsTrust>.

## How DAI-3.1T-v1-B200 was scored

The DAI-3.1T-v1-B200 score is a 100-row answer gate in terse mode. Every figure
below comes from `receipts/record_dai3100b_b200_gate100.json` (SHA-256
`bbc3f6ab39fa1456160405912e5c38f53d880ebfdbffb2c16bcd349089b3366c`).

| Setting | Value |
| --- | --- |
| Model | DAI-3.1T-v1-B200, ~3.12T parameters, 3,356 layers |
| Score | 97/100 (97.0%) terse; JSON schema 100%, grounding 97%, refusal 90%, obedience 100% |
| Dataset | Citation answer-gate set (`dev.jsonl`), 100-row gate slice; each row holds the question and the cited pages |
| Evaluation harness | `dai-gate2` citation answer-gate scorer (the same scorer as DAI-32B-v1): greedy decoding, terse budget 512 tokens, window 8,192 tokens, batch 8 |
| Hardware | One NVIDIA B200 180 GB GPU, 180 GB host RAM |
| Quantization | 4-bit load (BitsAndBytes NF4, double quant, bf16 compute); the receipt records the 4-bit envelope, 1,644.4 GB full-resident VRAM for the whole model |
| Test time | 9,984.7 s, finished 2026-12-17T23:40:51.788396+00:00 |

The harness scores each reply with mechanical checks only. A reply must be a
JSON object with `answer` and `citations`. Each citation quote must appear on
the page it names. A question the pages do not answer must be refused. The
reply must obey the answer format. No judge model and no human score is used.

## Commercial pricing (flat licence, zero per-token fees)

All DAI models are built in-house on DAI kernels with zero token cost. Every paid
plan is a flat licence fee. There is no per-token charge. Prices are in US dollars.

| Tier | Model | Monthly | Yearly |
| --- | --- | --- | --- |
| Edge & Workstation (self-serve) | DAI-0.5B-v8 | Free evaluation trial ($0) | — |
| Edge & Workstation (self-serve) | DAI-1.5B-DUS | $19 | — |
| Edge & Workstation (self-serve) | DAI-4B-DUS | $39 | — |
| Edge & Workstation (self-serve) | DAI-8B-DUS | $79 | — |
| Mid-Market Compliance & Server | DAI-14B Pro (Citation & Refusal Grounded) | $249 | $2,490 |
| Mid-Market Compliance & Server | DAI-32B Enterprise | $699 | $6,990 |
| Heavy & Frontier B200 | DAI-70B-v1 | $1,999 | $21,990 |
| Heavy & Frontier B200 | DAI-120B-v1-B200 | $3,999 | $43,990 |
| Heavy & Frontier B200 | DAI-700B-v1-B200 | $9,999 | $109,990 |
| Heavy & Frontier B200 | DAI-1.5T-v1-B200 | Testing Pending · Enterprise Invoicing | — |
| Heavy & Frontier B200 (Flagship) | DAI-3.1T-v1-B200 | $24,999 | $274,999 |
| Heavy & Frontier B200 | DAI-7.2T-v1-B200 | Testing Pending · Enterprise Invoicing | — |

DAI-3.1T-v1-B200 yearly billing gives 1 month free. It includes flat unlimited local
inference and zero per-token fees.

DAI-1.5T-v1-B200 and DAI-7.2T-v1-B200 are built, but testing has not been done yet.
Checkout stays closed for both models until their gate receipts pass 90%.

Other plans (unchanged):

- Damnit C++ Execution Engine lease: $19/mo individual, $59/mo commercial.
- DAI Shield & Optimize: $39.99/yr (1 PC), $79.99/yr (family up to 5 PCs).
- Subscribe and checkout: <https://damnit-ai.com/subscribe.html>
