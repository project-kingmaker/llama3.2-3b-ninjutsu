---
license: llama3.2
language:
- en
base_model: mlx-community/Llama-3.2-3B-Instruct-4bit
library_name: mlx
pipeline_tag: text-generation
tags:
- mlx
- llama-3.2
- 4bit
- coaching
- skill-acquisition
- pedagogy
- martial-arts
- ninjutsu
- apple-silicon
---

# 🥷 Llama 3.2 3B Instruct — Ninjutsu Coaching (Fused 4-Bit)

[![License: Llama 3.2](https://img.shields.io/badge/License-Llama%203.2-blue.svg)](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE)
[![Framework: MLX](https://img.shields.io/badge/Framework-Apple%20Silicon%20(MLX)-black.svg)](https://github.com/ml-explore/mlx)
[![Engine: llm-goalie](https://img.shields.io/badge/Engine-llm--goalie-blue.svg?logo=github)](https://github.com/project-kingmaker/llm-goalie)
[![Model Size: 1.8GB](https://img.shields.io/badge/Size-1.8%20GB%20(4--bit)-green.svg)](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-fused)
[![Base Model](https://img.shields.io/badge/Base%20Model-Llama--3.2--3B--Instruct--4bit-orange.svg)](https://huggingface.co/mlx-community/Llama-3.2-3B-Instruct-4bit)
[![Live Demo](https://img.shields.io/badge/Spaces-Live%20Demo-yellow.svg)](https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo)

A standalone 4-bit Apple Silicon fine-tune of **Llama-3.2-3B-Instruct**, specialized for **direct, actionable coaching in skill acquisition**. Distilled from the training principles of *Modern Applications of Ninjutsu*, this model eliminates conversational fluff and hedging to provide authoritative, structured, and progressive learning guidance.

---

### 📌 Model Selection: Which Version Should You Use?

| Model Version | Repository | Format | Best For |
|---|---|---|---|
| **⚡ Standalone Fused (This Repo)** | [itslenoid/llama3.2-3b-ninjutsu-fused](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-fused) | MLX 4-bit (~1.8 GB) | **Recommended for Mac.** Ready to run out-of-the-box on Apple Silicon with `mlx-lm`. |
| **📦 MLX LoRA Adapter** | [itslenoid/llama3.2-3b-ninjutsu](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu) | MLX (~27.8 MB) | Lightweight adapter weights if you already have `mlx-community/Llama-3.2-3B-Instruct-4bit` cached on Mac. |
| **📦 PyTorch PEFT Adapter** | [itslenoid/llama3.2-3b-ninjutsu-peft](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-peft) | PEFT / PyTorch (~27.8 MB) | Standard Hugging Face Transformers & PEFT workflows for **Linux / CUDA / Cloud**. |
| **🚀 Interactive Web Demo** | [itslenoid/llama3.2-3b-ninjutsu-demo](https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo) | Gradio / ZeroGPU | **Web Browser.** Try the model live without local setup. |

---

## 🎯 What This Model Does

Standard language models often respond to skill and coaching questions with generic advice, disclaimers, and conversational filler. This model is fine-tuned to act as a **deliberate practice coach**:

- **Direct & Actionable**: Tells you what physical or mental adjustments to execute, step-by-step.
- **Progressive Pedagogy**: Scaffolds complex movements or skills into digestible sub-skills and constraints.
- **Root-Cause Diagnostics**: Identifies mechanical and perceptual errors rather than merely repeating basic form tips.
- **Zero Hedging**: Authoritative, concise tone focused on performance feedback and deliberate repetition.

---

## 💡 Recommended Coaching Prompts

Try prompting the model with concrete training dilemmas or movement questions:

1. *"Break down a 15-minute deliberate practice session for developing hip drive in rotational strikes."*
2. *"I keep losing balance during rapid direction changes on uneven ground. Diagnose my mechanical error."*
3. *"Design a 3-stage progressive overload constraint drill for handling high-pressure sparring."*
4. *"How do I structure skill acquisition for a completely new motor pattern without ingraining bad habits?"*

---

## 🚀 Quick Start (MLX on Apple Silicon)

This model runs natively on Mac using [MLX](https://github.com/ml-explore/mlx-examples/tree/main/llms).

### 1. Install MLX-LM

```bash
pip install mlx-lm
```

### 2. Run via CLI

```bash
python -m mlx_lm.generate \
  --model itslenoid/llama3.2-3b-ninjutsu-fused \
  --prompt "Break down a 15-minute deliberate practice session for developing hip drive in rotational strikes." \
  --max-tokens 512 \
  --temp 0.7
```

### 3. Run in Python

```python
import mlx_lm

# Load standalone fused model directly
model, tokenizer = mlx_lm.load(
    "itslenoid/llama3.2-3b-ninjutsu-fused",
    tokenizer_config={"trust_remote_code": True},
)

response = mlx_lm.generate(
    model,
    tokenizer,
    prompt="How do I structure skill acquisition for a new motor pattern without ingraining bad habits?",
    max_tokens=512,
    temp=0.7,
    verbose=True,
)
print(response)
```

---

## 📊 Training & Technical Details

The model was fine-tuned natively on Apple Silicon using MLX LoRA, followed by weight fusion into 4-bit precision.

| Parameter | Value |
|---|---|
| **Base Architecture** | Llama 3.2 3B Instruct |
| **Base Model Weights** | `mlx-community/Llama-3.2-3B-Instruct-4bit` |
| **Quantization** | 4-bit (Group size: 64) |
| **LoRA Rank ($r$)** | 8 |
| **LoRA Scale ($\alpha$)** | 20.0 |
| **Tuned Layers** | 16 / 28 |
| **Learning Rate** | 5e-5 (AdamW) |
| **Training Steps** | 100 iterations (early stopped at step 75) |
| **Best Validation Loss** | **2.540** (at step 50) |
| **Perplexity (PPL)** | **19.05 → 12.68** (~33% relative improvement) |

### 🥅 Defensive Training & Evaluation with `llm-goalie`

This model was trained, tuned, and evaluated using [**llm-goalie**](https://github.com/project-kingmaker/llm-goalie), an open-source defensive fine-tuning and evaluation engine for Apple Silicon.

`llm-goalie` ran automated hyperparameter tournament sweeps with active early stopping to prevent overfitting, rigorously triangulating model quality against held-out perplexity (improving from **19.05 → 12.68**), catastrophic forgetting benchmarks, and strict rule-based control gates. To reproduce these results or fine-tune your own domain models locally, visit the [project-kingmaker/llm-goalie](https://github.com/project-kingmaker/llm-goalie) repository.

---

## 📚 About the Project & Source Material

This model distills pedagogical principles from ***Modern Applications of Ninjutsu***, a treatise on progressive skill acquisition, motor learning, constraint-led training, and martial arts pedagogy.

The training dataset transforms the book's frameworks on deliberate practice, neuromuscular adaptation, and physical discipline into instruction-following weights, producing an assistant capable of diagnosing mechanical breakdowns and prescribing structured drills.

- **Source Material**: [ninjainbrazil.com/book](https://ninjainbrazil.com/book)
- **Live Interactive Demo**: [Hugging Face Space](https://huggingface.co/spaces/itslenoid/llama3.2-3b-ninjutsu-demo)
- **Training Engine**: [project-kingmaker/llm-goalie](https://github.com/project-kingmaker/llm-goalie)
- **PyTorch PEFT Weights**: [itslenoid/llama3.2-3b-ninjutsu-peft](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu-peft)
- **MLX LoRA Adapter**: [itslenoid/llama3.2-3b-ninjutsu](https://huggingface.co/itslenoid/llama3.2-3b-ninjutsu)

---

## 📄 License

This model inherits the [Meta Llama 3.2 Community License](https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct/blob/main/LICENSE) from the base model.
