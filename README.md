# 🥷 Llama 3.2 3B Ninjutsu — Deliberate Practice & Skill Acquisition AI

[![Live Demo](https://img.shields.io/badge/🤗%20Hugging%20Face-Live%20Demo%20Space-ffcc00.svg?style=for-the-badge&logo=huggingface)](https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo)
[![Model Family](https://img.shields.io/badge/🤗%20Models-Hugging%20Face%20Hub-orange.svg?style=for-the-badge&logo=huggingface)](https://huggingface.co/models?search=itslenoid%2Fllama3.2-3b-ninjutsu)
[![Framework: MLX](https://img.shields.io/badge/Apple%20Silicon-MLX%20Native-000000.svg?style=for-the-badge&logo=apple)](https://github.com/ml-explore/mlx)
[![Framework: PyTorch](https://img.shields.io/badge/PyTorch-PEFT%20LoRA-ee4c2c.svg?style=for-the-badge&logo=pytorch)](https://github.com/huggingface/peft)
[![Engine: llm-goalie](https://img.shields.io/badge/Tuned%20With-llm--goalie-blue.svg?style=for-the-badge&logo=github)](https://github.com/project-kingmaker/llm-goalie)
[![License: Llama 3.2](https://img.shields.io/badge/License-Llama%203.2-blue.svg?style=for-the-badge)](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE)

> **A defensively fine-tuned, edge-optimized 3B parameter coaching model series engineered for direct, pedagogical skill acquisition, biomechanical diagnostics, and progressive overload drills — with zero conversational fluff or hedging.**

---

## 🎯 Executive Summary

General-purpose instruction-tuned LLMs routinely struggle when asked to coach physical or high-stakes skills: they default to verbose disclaimers, superficial safety caveats, and conversational padding ("*Sure, I'd be happy to help you with that! Remember to stay safe...*").

**`llama3.2-3b-ninjutsu`** is an end-to-end demonstration of **domain-specific instruction tuning and model alignment**:
- **Domain Specialization**: Distills pedagogical motor-learning frameworks and constraint-led coaching principles from *Modern Applications of Ninjutsu* into Llama 3.2 3B.
- **Rigorously Defended**: Tuned natively on Apple Silicon using [**`llm-goalie`**](https://github.com/project-kingmaker/llm-goalie) with automated hyperparameter tournament sweeps, active early stopping, and guardrails against catastrophic forgetting.
- **Quantifiable Quality**: Delivers a **~33% relative perplexity reduction** (**19.05 → 12.68**) on domain-specific held-out validation data while maintaining general reasoning integrity (`ARC-Easy`, `HellaSwag`).
- **Multi-Runtime Packaging**: Exported across native Apple Silicon 4-bit fused weights (`mlx-lm`, ~1.8 GB), modular MLX LoRA adapters (~27.8 MB), standard PyTorch PEFT adapters (~27.8 MB), and an interactive Hugging Face ZeroGPU demo.

---

## 🚀 Live Interactive Demo

Test the model in your browser with zero local installation:

👉 **[Try the Hugging Face Space Demo](https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo)**

---

## 📦 Model Family & Artifact Matrix

All model artifacts are open and hosted on the Hugging Face Hub:

| Model Format | Repository | Runtime / Target | Precision / Size | Recommended Use Case |
|---|---|---|---|---|
| **⚡ Standalone Fused** | [`itslenoid/llama3.2-3b-ninjutsu-fused`](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-fused) | Apple Silicon (`mlx-lm`) | 4-bit / **~1.8 GB** | **Mac (M1–M4).** Single-command out-of-the-box local inference. |
| **📦 MLX LoRA Adapter** | [`itslenoid/llama3.2-3b-ninjutsu`](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu) | Apple Silicon (`mlx-lm`) | LoRA / **~27.8 MB** | **Mac.** Lightweight adapter if base model is already cached. |
| **📦 PyTorch PEFT Adapter** | [`itslenoid/llama3.2-3b-ninjutsu-peft`](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-peft) | Linux / CUDA / Transformers | bfloat16 / **~27.8 MB** | **Cloud & Production.** PyTorch, vLLM, and standard Hugging Face pipelines. |
| **🌐 Interactive Space** | [`itslenoid/llama3.2-3b-ninjutsu-demo`](https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo) | Gradio / ZeroGPU | Web UI | **Instant Evaluation.** Browser-based experimentation without local GPU. |

---

## ⚔️ Behavioral Transformation: Base vs. Ninjutsu Coach

| Prompt Query | Standard Llama 3.2 3B Instruct | `llama3.2-3b-ninjutsu` (Fine-Tuned) |
|---|---|---|
| *"Break down a 15-minute deliberate practice session for developing hip drive in rotational strikes."* | Opens with polite pleasantries, recommends consulting a certified trainer, lists generic fitness tips (stretch, stay hydrated), and provides unstructured paragraphs. | **Zero fluff.** Prescribes a strict 3-phase progression (isolation → constraint-loaded reps → variable feedback integration) with explicit mechanical cues, rep schemes, and failure points. |
| *"I keep losing balance during rapid direction changes on uneven ground. Diagnose my mechanical error."* | Offers vague suggestions: "wear good shoes", "exercise your ankles", "slow down". | **Root-cause biomechanical audit:** Analyzes center-of-mass trajectory, ankle stiffness vs. knee flexion, gaze fixation errors, and prescribes environmental constraint drills. |

---

## 🛠️ Quick Start

### Option 1: Apple Silicon Native (MLX — Fastest on Mac)

Run the standalone fused 4-bit model directly on Apple Silicon in seconds:

```bash
# 1. Install MLX LM
pip install mlx-lm

# 2. Run directly from the command line
python -m mlx_lm.generate \
  --model itslenoid/llama3.2-3b-ninjutsu-fused \
  --prompt "Break down a 15-minute deliberate practice session for developing hip drive in rotational strikes." \
  --max-tokens 512 \
  --temp 0.7
```

**Python API:**
```python
import mlx_lm

model, tokenizer = mlx_lm.load("itslenoid/llama3.2-3b-ninjutsu-fused")
response = mlx_lm.generate(
    model,
    tokenizer,
    prompt="How do I structure skill acquisition for a new motor pattern without ingraining bad habits?",
    max_tokens=512,
    temp=0.7,
)
print(response)
```

---

### Option 2: Linux / CUDA / Cloud (PyTorch & Hugging Face PEFT)

Deploy the adapter on NVIDIA GPUs or cloud infrastructure:

```bash
pip install torch transformers peft accelerate
```

```python
import torch
from transformers import AutoModelForCausalLM, AutoTokenizer
from peft import PeftModel

base_model_id = "meta-llama/Llama-3.2-3B-Instruct"
adapter_id = "itslenoid/llama3.2-3b-ninjutsu-peft"

tokenizer = AutoTokenizer.from_pretrained(base_model_id)
base_model = AutoModelForCausalLM.from_pretrained(
    base_model_id,
    torch_dtype=torch.bfloat16,
    device_map="auto",
)
model = PeftModel.from_pretrained(base_model, adapter_id)
model.eval()

messages = [
    {
        "role": "system",
        "content": "You are an expert martial arts and skill acquisition coach. Provide direct, actionable, and structured guidance without conversational hedging or filler.",
    },
    {
        "role": "user",
        "content": "Design a 3-stage progressive overload constraint drill for handling high-pressure sparring.",
    },
]

input_ids = tokenizer.apply_chat_template(messages, add_generation_prompt=True, return_tensors="pt").to(model.device)

with torch.no_grad():
    outputs = model.generate(input_ids, max_new_tokens=512, temperature=0.7, top_p=0.9)

print(tokenizer.decode(outputs[0][input_ids.shape[1]:], skip_special_tokens=True))
```

---

## 🔬 Training Architecture & Defensive Engineering

The fine-tuning pipeline was driven by [**`llm-goalie`**](https://github.com/project-kingmaker/llm-goalie), an open-source defensive fine-tuning framework engineered for local hardware.

```
┌─────────────────────────────────┐
│   Curated Pedagogy Dataset      │
│ (Motor Learning & Ninjutsu)    │
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│       llm-goalie Engine         │
│  - Automated Tournament Sweeps  │
│  - Active Early Stopping        │
│  - PPL & Loss Validation Curves │
└────────────────┬────────────────┘
                 │
                 ▼
┌─────────────────────────────────┐
│   Defensive Evaluation Gates    │
│  - Perplexity: 19.05 → 12.68    │
│  - Forgetting Checks (ARC/Hella)│
│  - 6 Rule-Based Control Gates   │
└────────────────┬────────────────┘
                 │
        ┌────────┴────────┬────────────────┐
        ▼                 ▼                ▼
┌───────────────┐ ┌───────────────┐ ┌──────────────┐
│  MLX 4-bit    │ │   MLX LoRA    │ │ PyTorch PEFT │
│ Standalone    │ │    Adapter    │ │   Adapter    │
│    (~1.8 GB)  │ │   (~27.8 MB)  │ │  (~27.8 MB)  │
└───────────────┘ └───────────────┘ └──────────────┘
```

### Technical Hyperparameters & Metrics

| Hyperparameter / Metric | Specification |
|---|---|
| **Base Model** | Meta Llama 3.2 3B Instruct |
| **Quantization Scheme** | 4-bit (Group size: 64) via MLX |
| **LoRA Rank ($r$) / Scale ($\alpha$)** | $r = 8$, $\alpha = 20.0$ |
| **Targeted Projections** | `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` |
| **Tuned Layer Range** | 16 / 28 layers (Layers 12 through 27) |
| **Optimizer & Learning Rate** | AdamW, $\eta = 5\times 10^{-5}$ |
| **Early Stopping** | Triggered at step 75 (optimal validation checkpoint at step 50) |
| **Validation Loss ($L_{\text{val}}$)** | **2.540** |
| **Held-Out Perplexity (PPL)** | **19.05 → 12.68** (~33% relative gain) |
| **Catastrophic Forgetting Defenses** | Validated against `ARC-Easy` and `HellaSwag` control baselines |

---

## 💼 Technical Competencies Demonstrated

This project highlights hands-on capabilities across the modern AI/LLMOps lifecycle:

- **Domain-Specific Fine-Tuning**: Designing instruction-tuning datasets from unstructured domain texts into pedagogically sound conversational pairs.
- **Parameter-Efficient Fine-Tuning (PEFT / LoRA)**: Precision tuning of specific transformer layers to maximize transfer efficiency while preserving general reasoning.
- **On-Device / Edge Optimization**: Leveraging Apple Silicon's Unified Memory Architecture (UMA) with MLX for low-latency, memory-constrained 4-bit inference.
- **Defensive LLMOps & Guardrailing**: Implementing automated sweeps, early stopping criteria, validation loss convergence monitoring, and multi-gate forgetting checks.
- **Multi-Framework Distribution**: Building and publishing production-ready artifacts for both Apple MLX and standard PyTorch / Hugging Face ecosystems.
- **Full-Stack Deployment**: Shipping end-to-end user-facing interfaces with Hugging Face Spaces (Gradio + ZeroGPU).

---

## 📁 Repository Structure

```
.
├── README.md                      # Project overview and portfolio technical showcase
└── readmes/
    ├── README_fused.md            # Hugging Face model card: itslenoid/llama3.2-3b-ninjutsu-fused
    ├── README_mlx.md              # Hugging Face model card: itslenoid/llama3.2-3b-ninjutsu
    └── README_peft.md             # Hugging Face model card: itslenoid/llama3.2-3b-ninjutsu-peft
```

---

## 📚 References & Acknowledgments

- **Training Engine**: [project-kingmaker/llm-goalie](https://github.com/project-kingmaker/llm-goalie)
- **Pedagogical Source Material**: [*Modern Applications of Ninjutsu*](https://ninjainbrazil.com/book)
- **Base Architecture**: [Meta Llama 3.2 3B Instruct](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct)
- **Apple Silicon Framework**: [Apple Machine Learning Research (MLX)](https://github.com/ml-explore/mlx)

---

## 📄 License

This repository and model series inherit the [Meta Llama 3.2 Community License Agreement](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE).

