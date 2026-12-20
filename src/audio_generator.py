"""Batch Audio Generator: Reads an episode JSON manifest and generates separate
voiceover/dialogue MP3 files using the ElevenLabs Text-to-Speech API.
"""
import json
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

# Map character names (lowercased) to ElevenLabs Voice IDs.
# Replace these with your preferred voice IDs from https://elevenlabs.io/app/voice-library
DEFAULT_VOICE_MAP = {
    "julian": "21m00Tcm4TlvDq8ikWAM",
    "marcus": "AZnzlk1XvdvUeBnXmlld",
    "conspirator": "ErXwobaYiN019PkySvjV",
    "narrator": "EXAVITQu4vr4xnSDxMaL",
}


def generate_episode_audio(
    manifest_path: str,
    output_dir: str = "data/output/audio",
    voice_map: dict | None = None,
) -> list[Path]:
    """Generates one MP3 file per clip that contains a vo_track or dialogue_track."""
    api_key = os.getenv("ELEVENLABS_API_KEY", "").strip()
    if not api_key or api_key == "optional_elevenlabs_key_here":
        raise RuntimeError(
            "ELEVENLABS_API_KEY is missing. Add your free key to .env before running audio generation."
        )

    import requests

    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    out_dir = Path(output_dir) / manifest.get("episode", "episode")
    out_dir.mkdir(parents=True, exist_ok=True)

    voices = {**DEFAULT_VOICE_MAP, **(voice_map or {})}
    fallback_voice_id = next(iter(voices.values()))
    created_files: list[Path] = []

    for clip in manifest.get("clips", []):
        cid = clip.get("clip_id", "CLIP")
        audio = clip.get("audio", {})
        track = audio.get("vo_track") or audio.get("dialogue_track")
        if not track or not track.get("line"):
            continue

        speaker = str(track.get("speaker", "narrator")).strip()
        line = str(track["line"]).strip()
        voice_id = voices.get(speaker.lower(), fallback_voice_id)

        url = f"https://api.elevenlabs.io/v1/text-to-speech/{voice_id}"
        headers = {
            "Accept": "audio/mpeg",
            "Content-Type": "application/json",
            "xi-api-key": api_key,
        }
        payload = {
            "text": line,
            "model_id": "eleven_flash_v2_5",
            "voice_settings": {"stability": 0.5, "similarity_boost": 0.75},
        }

        resp = requests.post(url, json=payload, headers=headers, timeout=30)
        if resp.status_code != 200:
            print(f"[SKIP] {cid} ({speaker}): HTTP {resp.status_code} — {resp.text[:160]}")
            continue

        safe_speaker = speaker.lower().replace(" ", "_")
        out_file = out_dir / f"{cid}_{safe_speaker}.mp3"
        out_file.write_bytes(resp.content)
        created_files.append(out_file)
        print(f"[OK] Saved {out_file}")

    return created_files


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python src/audio_generator.py <path_to_manifest.json>")
        sys.exit(1)

    files = generate_episode_audio(sys.argv[1])
    print(f"\nGenerated {len(files)} audio clip(s).")
