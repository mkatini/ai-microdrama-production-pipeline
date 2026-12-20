# AI Microdrama Production Pipeline

An automated Python & Google Gemini pipeline that transforms raw novel manuscripts into structured, editable microdrama episode manifests, clean copy-paste prompt sheets for **Google Flow / Veo**, and batch-generated **ElevenLabs** voiceover tracks for assembly in CapCut, DaVinci Resolve, or Premiere Pro.

## Architecture

- `config/pipeline_config.yaml` — Global style anchor, aspect ratio (`9:16`), clip duration, Gemini model
- `data/manuscripts/` — Raw `.txt` / `.md` novel chapters
- `data/bible/` — Character & environment reference prompts/stills
- `data/manifests/` — Auto-generated episode JSON + Copy-Paste Flow Sheets (`.md`)
- `data/output/clips/` — Standalone raw MP4 video clips
- `data/output/audio/` — Batch-generated ElevenLabs MP3 voiceovers
- `data/output/final/` — Assembled episode MP4s
- `src/script_director.py` — Manuscript -> validated JSON manifest + Flow prompt sheet
- `src/audio_generator.py` — Episode JSON -> batch ElevenLabs MP3 voiceover tracks

## Quick Start

1. **Install dependencies:** `pip install -r requirements.txt requests`
2. **Configure API keys:** Copy `.env.example` to `.env` and add your `GEMINI_API_KEY` (and optional `ELEVENLABS_API_KEY`).
3. **Generate episode manifest & Google Flow copy-paste sheet:**
   `python src/script_director.py "data/manuscripts/Manuscript - Blood & Redemption.txt" EP01_Part1`
4. **Batch-generate voiceover MP3s from the manifest:**
   `python src/audio_generator.py "data/manifests/EP01_Part1.json"`

## Why Decouple Generation from Assembly?
All-in-one AI video tools lock scenes together and make surgical edits difficult. By exporting machine-readable JSON manifests alongside bracket-free prompt sheets and isolated audio tracks, you keep full creative control over framing, pacing, voiceover sync, and color grading in a real timeline editor.
