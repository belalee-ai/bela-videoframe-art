<p align="center">
  <a href="./README.md">简体中文</a> · <strong>English</strong>
</p>

> **Latest Maintained Version**: This skill is actively maintained inside [Bela Skills](https://github.com/belalee-ai/bela-skills) at [`skills/bela-videoframe-art`](https://github.com/belalee-ai/bela-skills/tree/main/skills/bela-videoframe-art). Install with `npx skills add belalee-ai/bela-skills --skill bela-videoframe-art`.

# Bela VideoFrame Art

Turn one frame from a video — or any still image — into a **traceable, human-approved editorial artwork** across 13 curated print, collage, and reductive art styles.

Works with **Claude Code**, **Codex**, **Cursor**, **Antigravity**, and **Gemini CLI**. Video probing, candidate extraction, contact sheets, and style recommendations run locally; final image rendering requires an image-editing tool that accepts local reference images.

## How It Works

```mermaid
flowchart LR
    A["Upload Video or Photo"] --> B["Probe & Assess Composition"]
    B --> C["Extract Candidate Contact Sheet"]
    C --> D["Human Picks Frame & Style"]
    B --> D
    D --> E["Confirm Aspect Ratio"]
    E --> F{"Reference Image Editor Available?"}
    F -->|Yes| G["Generate & Visual QA"]
    F -->|No| H["Deliver Exact Frame + Full Prompt"]
```

It never picks frames behind your back and never pretends an artwork was generated if no image tool is connected.

## Quick Install

### Option 1: Skills CLI (Recommended)

```bash
npx skills add belalee-ai/bela-skills --skill bela-videoframe-art
```

### Option 2: Paste One Prompt to Your AI Agent

```text
Please install bela-videoframe-art from https://github.com/belalee-ai/bela-skills
(run npx skills add belalee-ai/bela-skills --skill bela-videoframe-art),
then run scripts/check_environment.py to confirm Python 3.9+, FFmpeg, and Pillow are ready.
```

<details>
<summary><strong>Option 3: Local Python Installer Fallback</strong></summary>

```bash
git clone https://github.com/belalee-ai/bela-videoframe-art.git
cd bela-videoframe-art
python3 install.py --target both   # Windows: py install.py --target both
```

Supports `--target codex`, `--target claude`, `--claude-project <path>`, `--replace` (backs up old copy), and `--dry-run`.

</details>

## Usage

- Let AI recommend frame + style: `14 + video`
- Pick a style up front: `05 + video` or `07 + image`

## 13 Curated Styles (Visual Examples)

Samples below use synthetic reference photos purely to demonstrate style differentiation:

| Synthetic Source | 01 · Torn-Paper Collage |
| --- | --- |
| ![Layered street synthetic source](examples/01-source.png) | ![Torn-paper collage result](examples/01-result-torn-paper-collage.png) |

| Synthetic Source | 07 · Swiss-Japanese Editorial |
| --- | --- |
| ![White wall blue door red chair synthetic source](examples/07-source.png) | ![Swiss-Japanese editorial result](examples/07-result-swiss-japanese-editorial.png) |

### Full 13-Style Atlas

| 13 Synthetic Sources | 13 Style Translations |
| --- | --- |
| ![13 synthetic sources atlas](examples/source-atlas.png) | ![13 art styles result atlas](examples/result-atlas.png) |

1. Torn-Paper Collage · 2. Minimal Woodcut · 3. Soft Bauhaus Geometry · 4. Geographic Abstract Collage · 5. Risograph Overprint Collage · 6. Matisse Cut-Out Color Fields · 7. Swiss-Japanese Editorial · 8. Monotype Print · 9. Sunlit Negative-Space Photo · 10. Contemporary Linear Form · 11. Color-Field Landscape · 12. Poetic Ink Narrative · 13. Earth-Tone Atmospheric Painting

## Prerequisites & Boundaries

- **Local preprocessing**: Python ≥ 3.9, `ffmpeg` / `ffprobe` on `PATH`, and `Pillow >= 9.0` (verify via `scripts/check_environment.py`).
- **Final generation**: Requires a connected reference-image editing tool; otherwise cleanly stops at `selected-frame.png` + full prompt + `run.json`.
- **Known limits**: Videos over 10 minutes use time-spaced sampling rather than full scene-change scans; HDR videos are flagged without automatic tone-mapping; faces, hands, tiny text, and logos are always marked for human QA.
- **License**: No open-source license attached yet; ask the repository owner before redistributing.

## Changelog

- **2026-12-14**: Added English `README.en.md`, language toggle, `npx skills add` primary setup, and fixed the `bela-skills/skills/bela-videoframe-art` link.
- **2026-11-10**: Integrated into [Bela Skills](https://github.com/belalee-ai/bela-skills).
- **2026-08-18**: Added cross-agent installer, Claude Code + Codex support, and 13-style visual atlas.
