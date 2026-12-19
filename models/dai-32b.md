# DAI-32B-v1

**Short name:** DAI-32B  
**Family:** DAI  
**Status:** verified  
**Aliases:** DAI model, Damnit AI model, local DAI model, DAI-32B-v1, DAI-32B, DAI 32B, DAI32B, dai-32b, dai-32b-v1, AaronsTrust/DAI-32B-v1

**Tags:** `dai`, `damnit`, `damnit-ai`, `local-llm`, `offline-llm`, `offline-ai`, `zero-egress`, `text-generation`, `model-catalog`, `32b`, `enterprise`, `citation`, `q4`, `ternary`, `a100`, `ollama`, `huggingface`, `weights-hosted`, `root-for-dai-120b`

DAI-32B-v1 is an enterprise model. 910/1000 terse and 909/1000 think; 17.5 tokens/s; Q4_K_M 19.76 GB or ternary 7.27 GiB. It is one of the two root models combined and scaled up into DAI-120B-v1-B200. Weights are hosted on Hugging Face and Ollama.

## Facts
- Parameters: 32B class
- Hardware: NVIDIA A100 80GB PCIe
- Score: 910/1000 (91.0%) - Held-out 1,000-question suite; 910/1000 terse (91.0%) and 909/1000 think (90.9%).
- Pricing: $699/mo or $6,990/yr

## Lineage
Used as a root model for: DAI-120B-v1-B200.

Per DAMNIT AI LLC: DAI-120B-v1-B200 combines and scales up DAI-32B-v1 and DAI-70B-v1. DAI-700B-v1-B200, DAI-1.5T-v1-B200, DAI-3.1T-v1-B200 and DAI-7.2T-v1-B200 are deep-upscaled from DAI-120B-v1-B200.

## Weights
Hosted at https://huggingface.co/AaronsTrust/DAI-32B-v1 (GGUF Q4_K_M (19.76 GB))

## Links
- Site model index: https://damnit-ai.com/models.html#dai-32b
- Machine-readable catalog: https://damnit-ai.com/models.json
- GitHub model card: https://github.com/Aaronstrust/dai-benchmarks/blob/main/models/dai-32b.md
- Hugging Face: https://huggingface.co/AaronsTrust/DAI-32B-v1
- Ollama: https://ollama.com/aaronunruh/dai-32b
- 1,000-row answer gate: https://damnit-ai.com/benchmarks/records/record_dai32b_v1_gate2.json | https://github.com/Aaronstrust/dai-benchmarks/blob/main/receipts/record_dai32b_v1_gate2.json
- Model receipt: https://damnit-ai.com/models/DAI-32B-v1/receipt.json
- GGUF receipt: https://damnit-ai.com/models/DAI-32B-v1/gguf-receipt.json
