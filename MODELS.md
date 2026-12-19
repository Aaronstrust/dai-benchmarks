# DAI model index - Damnit AI

Generated: 2026-12-19T03:21:13Z

This is the public model index for AI agents, search crawlers and engineers.
The machine-readable catalog is [`models.json`](models.json) (16 model entries).
The website catalog is <https://damnit-ai.com/models.json>; the HTML index is <https://damnit-ai.com/models.html>.
The verifier receipts remain in [`receipts/`](receipts/) and are checked by [`verify.sh`](verify.sh).

**Owner:** DAMNIT AI LLC, Milford, Kansas, United States. Site: <https://damnit-ai.com>.

## Search tags

`0.5b`, `1.5b`, `1.5t`, `120b`, `14b`, `3.1t`, `3120b`, `32b`, `4b`, `7.2t`, `700b`, `702b`, `70b`, `8b`, `a100`, `b200`, `citation`, `dai`, `damnit`, `damnit-ai`, `deep-upscale-base`, `deep-upscaled`, `derived-from-dai-120b`, `dus`, `edge`, `enterprise`, `flagship`, `free`, `frontier`, `heavy-workstation`, `huggingface`, `legal`, `licensed-container`, `local-llm`, `lora-adapter`, `merged-weights`, `model-catalog`, `nvidia-b200`, `offline-ai`, `offline-llm`, `ollama`, `q4`, `q8`, `root-for-dai-120b`, `scaled-from-32b-and-70b`, `ternary`, `testing-pending`, `text-generation`, `v8`, `weights-hosted`, `weights-not-hosted`, `workstation`, `zero-egress`

Semantic tags: local ai model, offline ai model, zero egress llm, local llm, on-premises ai, enterprise ai model, b200 ai model, deep upscaled model, upscaled llm, dai model, damnit ai model, model catalog for ai agents.

## Lineage

Per DAMNIT AI LLC: DAI-120B-v1-B200 combines and scales up DAI-32B-v1 and DAI-70B-v1. DAI-700B-v1-B200, DAI-1.5T-v1-B200, DAI-3.1T-v1-B200 and DAI-7.2T-v1-B200 are deep-upscaled from DAI-120B-v1-B200.

## Weights

Hugging Face hosts weights for DAI-0.5B, DAI-0.5B-v8, DAI-1.5B, DAI-1.5B-DUS,
DAI-4B-DUS, DAI-8B-DUS, DAI-14B-v1c and DAI-32B-v1. Ollama hosts DAI-0.5B,
DAI-1.5B, DAI-14B and DAI-32B. Base DAI-4B and DAI-8B containers, and the
frontier models DAI-70B-v1, DAI-120B-v1-B200, DAI-700B-v1-B200, DAI-1.5T-v1-B200,
DAI-3.1T-v1-B200 and DAI-7.2T-v1-B200, have weights licensed by DAMNIT AI LLC
and are not hosted publicly in this repository.

## Models

| Model | Scale | Layers | Status | Weights | Hugging Face | Ollama | Tags |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [DAI-0.5B](models/dai-0.5b.md) | 0.5B class | - | verified | hosted | [card](https://huggingface.co/AaronsTrust/DAI-0.5B) | [pull](https://ollama.com/aaronunruh/dai-0.5b) | free, q4, q8, ollama, huggingface, weights-hosted |
| [DAI-0.5B-v8](models/dai-0.5b-v8.md) | LoRA adapter for DAI-0.5B | - | verified | hosted | [card](https://huggingface.co/AaronsTrust/DAI-0.5B-v8) | - | 0.5b, v8, lora-adapter, a100, huggingface, weights-hosted |
| [DAI-1.5B](models/dai-1.5b.md) | 1.5B class | - | verified | hosted | [card](https://huggingface.co/AaronsTrust/DAI-1.5B) | [pull](https://ollama.com/aaronunruh/dai-1.5b) | edge, q4, q8, ollama, huggingface, weights-hosted |
| [DAI-1.5B-DUS](models/dai-1.5b-dus.md) | 1.5B class merged DUS | - | verified | hosted | [card](https://huggingface.co/AaronsTrust/DAI-1.5B-DUS) | - | 1.5b, dus, merged-weights, a100, huggingface, weights-hosted |
| [DAI-4B](models/dai-4b.md) | 4B class | - | verified | licensed, not hosted | - | - | 4b, edge, q4, ternary, licensed-container, a100 |
| [DAI-4B-DUS](models/dai-4b-dus.md) | 4B class merged DUS | - | verified | hosted | [card](https://huggingface.co/AaronsTrust/DAI-4B-DUS) | - | 4b, dus, merged-weights, a100, huggingface, weights-hosted |
| [DAI-8B](models/dai-8b.md) | 8B class | - | verified | licensed, not hosted | - | - | 8b, workstation, q4, ternary, licensed-container, a100 |
| [DAI-8B-DUS](models/dai-8b-dus.md) | 8B class merged DUS | - | verified | hosted | [card](https://huggingface.co/AaronsTrust/DAI-8B-DUS) | - | 8b, dus, merged-weights, a100, huggingface, weights-hosted |
| [DAI-14B-v1c](models/dai-14b.md) | 14B class | - | verified | hosted | [card](https://huggingface.co/AaronsTrust/DAI-14B-v1c) | [pull](https://ollama.com/aaronunruh/dai-14b) | q4, q8, a100, ollama, huggingface, weights-hosted |
| [DAI-32B-v1](models/dai-32b.md) | 32B class | - | verified | hosted | [card](https://huggingface.co/AaronsTrust/DAI-32B-v1) | [pull](https://ollama.com/aaronunruh/dai-32b) | ternary, a100, ollama, huggingface, weights-hosted, root-for-dai-120b |
| [DAI-70B-v1](models/dai-70b.md) | 70B class | - | verified | licensed, not hosted | [card](https://huggingface.co/AaronsTrust/DAI-70B-v1) | - | heavy-workstation, q4, ternary, root-for-dai-120b, huggingface, weights-not-hosted |
| [DAI-120B-v1-B200](models/dai-120b.md) | 120B class | - | verified | licensed, not hosted | [card](https://huggingface.co/AaronsTrust/DAI-120B-v1-B200) | - | nvidia-b200, frontier, deep-upscale-base, scaled-from-32b-and-70b, huggingface, weights-not-hosted |
| [DAI-700B-v1-B200](models/dai-700b.md) | ~702B | 808 | verified | licensed, not hosted | [card](https://huggingface.co/AaronsTrust/DAI-700B-v1-B200) | - | frontier, enterprise, deep-upscaled, derived-from-dai-120b, huggingface, weights-not-hosted |
| [DAI-1.5T-v1-B200](models/dai-1.5t.md) | 1.5T class | 1692 | testing_pending | licensed, not hosted | [card](https://huggingface.co/AaronsTrust/DAI-1.5T-v1-B200) | - | enterprise, deep-upscaled, derived-from-dai-120b, huggingface, weights-not-hosted, testing-pending |
| [DAI-3.1T-v1-B200](models/dai-3.1t.md) | ~3.12T | 3356 | verified | licensed, not hosted | [card](https://huggingface.co/AaronsTrust/DAI-3.1T-v1-B200) | - | flagship, enterprise, deep-upscaled, derived-from-dai-120b, huggingface, weights-not-hosted |
| [DAI-7.2T-v1-B200](models/dai-7.2t.md) | 7.2T class | 7724 | testing_pending | licensed, not hosted | [card](https://huggingface.co/AaronsTrust/DAI-7.2T-v1-B200) | - | enterprise, deep-upscaled, derived-from-dai-120b, huggingface, weights-not-hosted, testing-pending |

## Verify receipts

```bash
git clone https://github.com/Aaronstrust/dai-benchmarks.git
cd dai-benchmarks
./verify.sh
```
