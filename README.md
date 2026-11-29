# 🥷 Llama 3.2 3B Instruct — Ninjutsu Coaching Models

This repository houses documentation and model card definitions for the **`llama3.2-3b-ninjutsu`** fine-tuned coaching model series.

Trained and evaluated defensively using [**llm-goalie**](https://github.com/project-kingmaker/llm-goalie), these models specialize in direct, actionable coaching for progressive skill acquisition, motor learning, and deliberate practice without conversational filler or hedging.

## 📦 Model Family on Hugging Face

| Model Format | Repository | Platform | Size |
|---|---|---|---|
| **⚡ Standalone Fused** | [`itslenoid/llama3.2-3b-ninjutsu-fused`](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-fused) | Apple Silicon / `mlx-lm` | ~1.8 GB |
| **📦 MLX LoRA Adapter** | [`itslenoid/llama3.2-3b-ninjutsu`](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu) | Apple Silicon / `mlx-lm` | ~27.8 MB |
| **📦 PyTorch PEFT Adapter** | [`itslenoid/llama3.2-3b-ninjutsu-peft`](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-peft) | Linux / CUDA / Transformers | ~27.8 MB |
| **🚀 Interactive Space Demo** | [`itslenoid/llama3.2-3b-ninjutsu-demo`](https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo) | Gradio / Web Browser | ZeroGPU |

## 🥅 Training Engine: `llm-goalie`

The models were trained and benchmarked natively on Apple Silicon using [**`llm-goalie`**](https://github.com/project-kingmaker/llm-goalie):
- Automated hyperparameter tournament sweep across LoRA ranks, scaling factors, and learning rates
- Active early stopping on validation loss curves
- Multi-dimensional defense: held-out perplexity reduction (**19.05 → 12.68**, ~33% relative improvement), catastrophic forgetting benchmarks (`ARC-Easy`, `HellaSwag`), and 6 rule-based control gates.

## 📁 Repository Structure

```
.
├── README.md                      # This overview
└── readmes/
    ├── README_fused.md            # Model card for itslenoid/llama3.2-3b-ninjutsu-fused
    ├── README_mlx.md              # Model card for itslenoid/llama3.2-3b-ninjutsu
    └── README_peft.md             # Model card for itslenoid/llama3.2-3b-ninjutsu-peft
```
