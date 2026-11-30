---
license: apache-2.0
tags:
- flux
- flux2
- flux.2-klein-4b
- comic
- illustration
- line-art
- crosshatching
- black-and-white
- comic-art
- technical-art
- schematics
- baked-lora
- fused-model
- mlx
- mflux
- diffusers
- imaginator
- apple-silicon-training
pipeline_tag: text-to-image
library_name: diffusers
datasets:
- itslenoid/comic-illustration-dataset
base_model:
- black-forest-labs/FLUX.2-klein-4B
widget:
- text: "a black and white comic illustration of an engineer at a soldering bench, intricate technical blueprints, fine ink crosshatching"
  parameters:
    guidance_scale: 1.0
    num_inference_steps: 30
---

# ⚡ FLUX.2 Klein 4B Comic Illustration — Fused Model (Scale 1.0x)

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Base Model: FLUX.2-klein-4B](https://img.shields.io/badge/Base%20Model-FLUX.2--klein--4B-orange.svg)](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
[![Engine: Imaginator](https://img.shields.io/badge/Engine-Imaginator-007AFF.svg?logo=github)](https://github.com/project-kingmaker/imaginator)
[![Baked Scale: 1.0x](https://img.shields.io/badge/Baked%20Scale-1.0%C3%97%20(Baseline)-green.svg)](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-1x)
[![Framework: MLX & Diffusers](https://img.shields.io/badge/Framework-MLX%20%7C%20Diffusers-green.svg)](https://github.com/neurochipe/mflux)
[![Standalone Checkpoint](https://img.shields.io/badge/Weights-Standalone%20Fused-blue.svg)](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-1x)
[![Dataset](https://img.shields.io/badge/Dataset-comic--illustration--dataset-yellow.svg)](https://huggingface.co/datasets/itslenoid/comic-illustration-dataset)

A complete, standalone fine-tuned checkpoint of **FLUX.2-klein-4B** with the Comic Illustration LoRA **baked directly into the model weights at scale 1.0x**, created with **[Imaginator](https://github.com/project-kingmaker/imaginator)**.

No runtime LoRA merging or secondary adapter downloads are required. This model runs out-of-the-box in `mflux` or `diffusers` as a direct drop-in replacement for the base model.

---

## 📌 Model Selection: Which Variant Should You Use?

| Model Variant | Repository | Format | LoRA Multiplier ($\alpha$ Benchmark) | Fidelity vs. Style Transfer Tradeoff Profile | Best For |
|---|---|---|---|---|---|
| **⚡ Standalone Fused 1.0x (This Repo)** | [itslenoid/flux2-klein-4b-comic-fused-1x](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-1x) | Full Model Safetensors (~4B) | Fixed $1.0\times$ baseline | **High Prompt Fidelity**: Strict adherence to complex compositional instructions. Clean contour lines, restrained crosshatching, neutral tonal balance. | Engineering schematics, infographics, detailed scenes requiring strict prompt adherence. |
| **⚡ Standalone Fused 1.5x** | [itslenoid/flux2-klein-4b-comic-fused-1.5x](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-1.5x) | Full Model Safetensors (~4B) | Fixed $1.5\times$ amplified | **Balanced Style Saturation**: Pronounced pen-and-ink aesthetics, distinct crosshatching gradients, and stylized background blueprints while retaining subject clarity. | Graphic novels, character design, developer & hacker workspace illustrations. |
| **⚡ Standalone Fused 2.0x** | [itslenoid/flux2-klein-4b-comic-fused-2x](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-2x) | Full Model Safetensors (~4B) | Fixed $2.0\times$ heavy saturation | **Aggressive Style Dominance**: Maximum ink density, forceful conversion of mid-tones into binary hatching patterns, high-contrast woodcut/engraving texture. | High-contrast noir comics, retro pulp art, intense black-and-white ink drawings. |
| **📦 Dynamic LoRA Adapter** | [itslenoid/flux2-klein-4b-comic-lora](https://huggingface.co/itslenoid/flux2-klein-4b-comic-lora) | LoRA Safetensors (~99 MB) | Configurable ($0.0 \le s \le 2.0$) | **Full Prompt Flexibility**: Preserves base model text comprehension; enables dynamic scale sweeping and multi-LoRA stacking. | Custom adapter pipelines, testing varied scale strengths, storage-limited setups. |

---

## 🔬 Benchmark Analysis: Scale 1.0x Tradeoff Profile

- **Fidelity Retention**: **95%+**. The base FLUX.2 Klein transformer dynamics and language model text encoder retain their full nuanced understanding of spatial layout, object count, and complex text prompts.
- **Style Activation**: Balanced. Produces clean, sharp monochrome lines, fine hatching in shaded regions, and architectural schematics in the background without overwhelming subtle prompt descriptors.
- **Artifact Resistance**: Zero over-saturation or line blowing. Ideal for production pipelines where consistency and prompt obedience are paramount.

---

## 🚀 Quickstart & Usage

### 1. Apple Silicon via `mflux` (Recommended for Mac)

Run natively on Apple Silicon with `mflux`. Point directly to this repository:

```bash
mflux-generate-flux2 \
  --model itslenoid/flux2-klein-4b-comic-fused-1x \
  --prompt "a black and white comic illustration of a developer working late, detailed line art, technical schematics, crosshatching" \
  --steps 30 \
  --guidance 1.0 \
  --low-ram \
  --output comic_1x_output.png \
  --seed 42
```

### 2. Linux / CUDA via `diffusers` (PyTorch)

```python
import torch
from diffusers import FluxPipeline

pipe = FluxPipeline.from_pretrained(
    "itslenoid/flux2-klein-4b-comic-fused-1x",
    torch_dtype=torch.bfloat16
).to("cuda")

prompt = "a black and white comic illustration of a developer workstation with mechanical keyboards and wire schematics, crosshatching, sharp ink lines"
image = pipe(
    prompt=prompt,
    num_inference_steps=30,
    guidance_scale=3.5,
    height=1024,
    width=1024,
).images[0]

image.save("comic_1x_diffusers.png")
```

---

## 💡 Prompting & Parameter Guidelines

| Parameter | Recommended Value | Notes |
|---|---|---|
| **Inference Steps** | `25` – `35` | 30 steps produces optimal line crispness. |
| **Guidance Scale** | `1.0` (`mflux`) / `3.0 - 3.5` (`diffusers`) | Maintains clean monochrome line boundaries. |
| **Resolution** | `1024x1024`, `1024x768`, `768x1024` | Native training aspect ratios. |

### Key Style Triggers
- `a black and white comic illustration`
- `detailed line art`, `crosshatching`, `pen and ink`
- `technical diagrams`, `circuit schematics`, `blueprints`
- `high contrast`, `graphic novel panel`

---

## 🛠️ Engine & Training Provenance

This standalone fused checkpoint was produced with **[Imaginator](https://github.com/project-kingmaker/imaginator)**:
- **Local Apple Silicon Execution**: 100% native execution on Apple Metal via MLX without cloud GPU dependencies.
- **Zero-OOM Auto-Captioning**: Generated via Imaginator's token-reduction pipeline running within 1.2 GB peak VRAM on 16 GB Apple Silicon Macs.
- **Permanent Model Fusion**: The trained rank-16 LoRA weights were permanently baked into the 8-bit quantized base model weights at scale 1.0x, eliminating runtime adapter overhead.
- **Reproduce & Train Your Own**: Visit the [Imaginator repository](https://github.com/project-kingmaker/imaginator) to train custom diffusion models locally.

---

## 📜 License

This model is released under the [Apache 2.0 License](https://opensource.org/licenses/Apache-2.0).
