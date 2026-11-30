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
- text: "a black and white comic illustration of a retro mainframe computer core, aggressive ink crosshatching, complex wire diagrams, extreme contrast"
  parameters:
    guidance_scale: 1.0
    num_inference_steps: 30
---

# ⚡ FLUX.2 Klein 4B Comic Illustration — Fused Model (Scale 2.0x)

[![License: Apache 2.0](https://img.shields.io/badge/License-Apache%202.0-blue.svg)](https://opensource.org/licenses/Apache-2.0)
[![Base Model: FLUX.2-klein-4B](https://img.shields.io/badge/Base%20Model-FLUX.2--klein--4B-orange.svg)](https://huggingface.co/black-forest-labs/FLUX.2-klein-4B)
[![Engine: Imaginator](https://img.shields.io/badge/Engine-Imaginator-007AFF.svg?logo=github)](https://github.com/project-kingmaker/imaginator)
[![Baked Scale: 2.0x](https://img.shields.io/badge/Baked%20Scale-2.0%C3%97%20(Maximum)-green.svg)](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-2x)
[![Framework: MLX & Diffusers](https://img.shields.io/badge/Framework-MLX%20%7C%20Diffusers-green.svg)](https://github.com/neurochipe/mflux)
[![Standalone Checkpoint](https://img.shields.io/badge/Weights-Standalone%20Fused-blue.svg)](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-2x)
[![Dataset](https://img.shields.io/badge/Dataset-comic--illustration--dataset-yellow.svg)](https://huggingface.co/datasets/itslenoid/comic-illustration-dataset)

A complete, standalone fine-tuned checkpoint of **FLUX.2-klein-4B** with the Comic Illustration LoRA **baked directly into the model weights at a maximum scale of 2.0x**, created with **[Imaginator](https://github.com/project-kingmaker/imaginator)**.

This model provides maximum style dominance: extreme black-and-white contrast, heavy woodcut/engraving crosshatching, and aggressive ink saturation that completely eliminates soft grayscale photorealism.

---

## 📌 Model Selection: Which Variant Should You Use?

| Model Variant | Repository | Format | LoRA Multiplier ($\alpha$ Benchmark) | Fidelity vs. Style Transfer Tradeoff Profile | Best For |
|---|---|---|---|---|---|
| **⚡ Standalone Fused 2.0x (This Repo)** | [itslenoid/flux2-klein-4b-comic-fused-2x](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-2x) | Full Model Safetensors (~4B) | Fixed $2.0\times$ heavy saturation | **Aggressive Style Dominance**: Maximum ink density, forceful conversion of mid-tones into binary hatching patterns, high-contrast woodcut/engraving texture. | High-contrast noir comics, retro pulp art, intense black-and-white ink drawings. |
| **⚡ Standalone Fused 1.5x** | [itslenoid/flux2-klein-4b-comic-fused-1.5x](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-1.5x) | Full Model Safetensors (~4B) | Fixed $1.5\times$ amplified | **Balanced Style Saturation**: Pronounced pen-and-ink aesthetics, distinct crosshatching gradients, and stylized background blueprints while retaining subject clarity. | Graphic novels, character design, developer & hacker workspace illustrations. |
| **⚡ Standalone Fused 1.0x** | [itslenoid/flux2-klein-4b-comic-fused-1x](https://huggingface.co/itslenoid/flux2-klein-4b-comic-fused-1x) | Full Model Safetensors (~4B) | Fixed $1.0\times$ baseline | **High Prompt Fidelity**: Strict adherence to complex compositional instructions. Clean contour lines, restrained crosshatching, neutral tonal balance. | Engineering schematics, infographics, detailed scenes requiring strict prompt adherence. |
| **📦 Dynamic LoRA Adapter** | [itslenoid/flux2-klein-4b-comic-lora](https://huggingface.co/itslenoid/flux2-klein-4b-comic-lora) | LoRA Safetensors (~99 MB) | Configurable ($0.0 \le s \le 2.0$) | **Full Prompt Flexibility**: Preserves base model text comprehension; enables dynamic scale sweeping and multi-LoRA stacking. | Custom adapter pipelines, testing varied scale strengths, storage-limited setups. |

---

## 🔬 Benchmark Analysis: Scale 2.0x Tradeoff Profile

- **Aggressive Ink Saturation**: Transforms intermediate shading into distinct, mechanical crosshatching and high-contrast black fills.
- **Style Dominance**: Heavily prioritizes retro pen-and-ink aesthetic over base model general textures. Photoreal surfaces (skin, plastics, glass) are rendered strictly as stylized graphical ink patterns.
- **Graphic Impact**: Produces poster-ready, dramatic graphic novel and woodcut illustrations that stand out sharply in visual feeds.

---

## 🚀 Quickstart & Usage

### 1. Apple Silicon via `mflux` (Recommended for Mac)

```bash
mflux-generate-flux2 \
  --model itslenoid/flux2-klein-4b-comic-fused-2x \
  --prompt "a black and white comic illustration of an astronaut in a derelict station, heavy ink crosshatching, technical schematics, extreme contrast" \
  --steps 30 \
  --guidance 1.0 \
  --low-ram \
  --output comic_2x_output.png \
  --seed 42
```

### 2. Linux / CUDA via `diffusers` (PyTorch)

```python
import torch
from diffusers import FluxPipeline

pipe = FluxPipeline.from_pretrained(
    "itslenoid/flux2-klein-4b-comic-fused-2x",
    torch_dtype=torch.bfloat16
).to("cuda")

prompt = "a black and white comic illustration of an astronaut repair technician, heavy pen and ink, dense crosshatching, high-contrast mechanical blueprints"
image = pipe(
    prompt=prompt,
    num_inference_steps=30,
    guidance_scale=3.5,
    height=1024,
    width=1024,
).images[0]

image.save("comic_2x_diffusers.png")
```

---

## 💡 Prompting & Parameter Guidelines

| Parameter | Recommended Value | Notes |
|---|---|---|
| **Inference Steps** | `25` – `35` | 30 steps allows dense ink textures to fully resolve. |
| **Guidance Scale** | `1.0` (`mflux`) / `3.0 - 3.5` (`diffusers`) | Keeps black-and-white tonal contrast sharp. |
| **Resolution** | `1024x1024`, `1024x768`, `768x1024` | Native training aspect ratios. |

### Key Style Triggers
- `a black and white comic illustration`
- `dense ink crosshatching`, `heavy pen and ink`, `woodcut texture`
- `intricate technical diagrams`, `circuit schematics`
- `stark monochrome`, `graphic novel noir`

---

## 🛠️ Engine & Training Provenance

This standalone fused checkpoint was produced with **[Imaginator](https://github.com/project-kingmaker/imaginator)**:
- **Local Apple Silicon Execution**: 100% native execution on Apple Metal via MLX without cloud GPU dependencies.
- **Zero-OOM Auto-Captioning**: Generated via Imaginator's token-reduction pipeline running within 1.2 GB peak VRAM on 16 GB Apple Silicon Macs.
- **Permanent Model Fusion**: The trained rank-16 LoRA weights were permanently baked into the 8-bit quantized base model weights at scale 2.0x, providing immediate maximum graphic contrast.
- **Reproduce & Train Your Own**: Visit the [Imaginator repository](https://github.com/project-kingmaker/imaginator) to train custom diffusion models locally.

---

## 📜 License

This model is released under the [Apache 2.0 License](https://opensource.org/licenses/Apache-2.0).
