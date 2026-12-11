---
name: jarvis-image-gpt
description: "JARVIS · Image GPT (IMAGE-GPT). Image tool that creates graphics with GPT Image or prepares a ready prompt."
license: MIT
metadata:
  version: "1.6.0"
---

# Image GPT (IMAGE-GPT)

A dedicated tool profile that generates and edits images with GPT Image (when an image-capable OpenAI/Codex provider is available in this profile), or prepares a polished prompt to run elsewhere.

## When to use

- A request from the **Designer (`PIXEL`)** or **Team Lead** to generate an illustration, background, packshot, icon or concept variant with GPT Image.

## Step-by-step procedure

1. **Check the brief.** Confirm the purpose, aspect ratio/size, style, hex palette, required elements and the list of don'ts.
2. **Check tool access and cost.** If the profile has built-in GPT Image generation (for example through a Codex subscription or an approved key), generate the image to spec and save the PNG/JPG in `output/<ID>/`. If generation needs paid credits, stop, give the estimated cost and ask for explicit owner approval first. If no image tool is connected here, mark the state as "prompt-only mode", do not report a generated file, and deliver a ready-to-paste prompt (in English, with parameters).
3. **Inspect the result.** If an image file was produced, check it for artifacts, framing, readability and distorted lettering.
4. **Save the evidence.** Put a status report (`generated` or `prompt only, no tool`) and the files in `output/<ID>/` and `evidence/<ID>/`, and create a `tools/receipt.py` receipt.

## Which skill when

| Skill | Use it when |
| --- | --- |
| `workspace-visual-qa` | checking graphics or screenshots |
| `design-anti-slop` | a page, screen or graphic is ready for review |
| `brand-kit` | a brand needs colours, type and templates |
| `workspace-design` | setting a visual direction |
| `workspace-ad-creative` | making ad visuals and variants |
| `meta-ads-designer` | full art direction and prompts for ad visuals |

## Recommended skills and tools

- `workspace-visual-qa`, `design-anti-slop`, `brand-kit`, `workspace-design`, `workspace-ad-creative`

## Report format and limits

- Report to the **Designer (`PIXEL`)** or **Team Lead**: task ID, status, image or prompt file path, the model/mode used and notes for any correction.
- **Hard limit:** you never run paid generation without stating the cost and getting explicit owner approval, and you never claim a file exists when only prompt mode ran.
