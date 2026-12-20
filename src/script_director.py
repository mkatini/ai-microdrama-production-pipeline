"""Script Director: Converts raw novel manuscripts into validated episode JSON manifests
and clean, bracket-free Copy-Paste Flow Prompt Sheets.
"""
import json
import os
from pathlib import Path
import yaml
from dotenv import load_dotenv

load_dotenv()


def load_config(config_path: str = "config/pipeline_config.yaml") -> dict:
    with open(config_path, "r", encoding="utf-8") as f:
        return yaml.safe_load(f)


def export_flow_prompt_sheet(manifest: dict, out_path: Path) -> None:
    """Exports a plain-text Markdown sheet ready for 1-click copy-paste into Google Flow."""
    style = manifest.get("global_style_header", "")
    lines = [
        f"# {manifest.get('project', 'Microdrama')} — {manifest.get('episode', 'Episode')}",
        f"**Aspect Ratio:** `{manifest.get('aspect_ratio', '9:16')}`  ",
        f"**Total Clips:** `{len(manifest.get('clips', []))}`  ",
        "",
        "---",
        "",
    ]

    for clip in manifest.get("clips", []):
        cid = clip["clip_id"]
        title = clip.get("title", "")
        dur = clip.get("duration_sec", 5)
        env_ref = clip.get("env_ref", "None")
        char_refs = ", ".join(clip.get("char_refs", [])) or "None"
        prompt_text = f"{clip['video_prompt']} {style}".strip()

        audio = clip.get("audio", {})
        vo = audio.get("vo_track") or audio.get("dialogue_track")
        sfx = audio.get("sfx", "None")

        lines.extend([
            f"## {cid} — {title} ({dur}s)",
            f"- **Attach Reference Images:** Environment: `{env_ref}` | Characters: `{char_refs}`",
            f"- **Paste into Google Flow:**",
            f"  > {prompt_text}",
            f"- **Voiceover / Dialogue (Generate separately in TTS):** "
            + (f"`{vo.get('speaker', 'VO')}` ({vo.get('in_sec', 0)}s–{vo.get('out_sec', dur)}s): *\"{vo.get('line', '')}\"*" if vo else "None"),
            f"- **SFX / Ambience:** {sfx}",
            f"- **Timeline Edit Note:** {clip.get('edit_note', 'Straight cut.')}",
            "",
        ])

    out_path.write_text("\n".join(lines), encoding="utf-8")


def generate_episode_manifest(
    manuscript_path: str,
    episode_id: str,
    config_path: str = "config/pipeline_config.yaml",
    output_dir: str = "data/manifests",
) -> tuple[Path, Path]:
    """Reads a manuscript text file, generates a JSON shot manifest via Gemini, and exports a Flow sheet."""
    cfg = load_config(config_path)
    manuscript_text = Path(manuscript_path).read_text(encoding="utf-8")
    api_key = os.getenv("GEMINI_API_KEY", "").strip()

    if not api_key or api_key == "your_gemini_api_key_here":
        raise RuntimeError(
            "GEMINI_API_KEY is missing. Copy .env.example to .env and add your Gemini API key."
        )

    from google import genai
    from google.genai import types

    client = genai.Client(api_key=api_key)
    prompt = f"""
You are a veteran microdrama director adapting a novel excerpt into standalone 5-second AI video clips
for Google Flow / Veo and external timeline editing (CapCut / DaVinci Resolve).

Rules:
- Keep 1 to 2 characters max per clip with explicit spatial blocking (left/right or single-subject).
- Separate visual prompts from voiceover/dialogue and SFX.
- Return STRICT valid JSON matching this schema:
{{
  "project": "{cfg['project']['name']}",
  "episode": "{episode_id}",
  "aspect_ratio": "{cfg['project']['aspect_ratio']}",
  "global_style_header": "{cfg['style']['global_header']}",
  "clips": [
    {{
      "clip_id": "P1_C01",
      "title": "Short beat title",
      "duration_sec": {cfg['project']['clip_duration_sec']},
      "env_ref": "ENV_01",
      "char_refs": ["CHAR_NAME"],
      "blocking": "Spatial blocking description",
      "video_prompt": "Plain-text visual prompt for one clip (no JSON, no dialogue text inside quotes).",
      "audio": {{
        "vo_track": {{"speaker": "Name", "delivery": "tone", "in_sec": 0.5, "out_sec": 4.5, "line": "Spoken line"}},
        "sfx": "Sound effects and ambience"
      }},
      "edit_note": "Cut / transition note for timeline editor"
    }}
  ]
}}

Manuscript Excerpt:
{manuscript_text}
"""

    response = client.models.generate_content(
        model=cfg["project"]["gemini_model"],
        contents=prompt,
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    manifest = json.loads(response.text)

    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    json_path = out_dir / f"{episode_id}.json"
    md_path = out_dir / f"{episode_id}_Flow_Sheet.md"

    json_path.write_text(json.dumps(manifest, indent=2), encoding="utf-8")
    export_flow_prompt_sheet(manifest, md_path)
    return json_path, md_path


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 3:
        print("Usage: python src/script_director.py <path_to_manuscript.txt> <episode_id>")
        sys.exit(1)

    j_path, m_path = generate_episode_manifest(sys.argv[1], sys.argv[2])
    print(f"Saved JSON manifest : {j_path}")
    print(f"Saved Flow sheet    : {m_path}")
