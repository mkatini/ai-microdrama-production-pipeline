"""Timeline Assembler (v2): Stitches standalone Flow/Veo MP4 clips with smooth
crossfade transitions, subtle slow-motion pacing control, fade-in/out from black,
and synced ElevenLabs MP3 voiceovers.
"""
import json
from pathlib import Path
from moviepy import (
    VideoFileClip,
    AudioFileClip,
    CompositeAudioClip,
    concatenate_videoclips,
    vfx,
)


def assemble_episode(
    manifest_path: str,
    clips_dir: str = "data/output/clips",
    audio_dir: str = "data/output/audio",
    output_dir: str = "data/output/final",
    fade_sec: float = 0.6,
    vo_lead_in: float = 0.4,
    speed_factor: float = 0.85,
) -> Path:
    """
    Parameters
    ----------
    fade_sec : float
        Crossfade overlap duration (seconds) between consecutive clips.
    vo_lead_in : float
        Seconds of visual breathing room before each voiceover starts.
    speed_factor : float
        Playback speed multiplier (< 1.0 slows clips slightly for dramatic pacing;
        set to 1.0 for original speed).
    """
    manifest = json.loads(Path(manifest_path).read_text(encoding="utf-8"))
    episode = manifest.get("episode", "episode")

    ep_clips_dir = Path(clips_dir) / episode
    ep_audio_dir = Path(audio_dir) / episode
    out_dir = Path(output_dir)
    out_dir.mkdir(parents=True, exist_ok=True)

    raw_items = []
    open_resources = []

    for clip_meta in manifest.get("clips", []):
        cid = clip_meta["clip_id"]
        video_path = ep_clips_dir / f"{cid}.mp4"
        if not video_path.exists():
            print(f"[SKIP] Missing video clip: {video_path}")
            continue

        # Load video, mute Flow's AI audio, and apply gentle pacing slow-down
        v_clip = VideoFileClip(str(video_path)).without_audio()
        open_resources.append(v_clip)

        if speed_factor != 1.0:
            v_clip = v_clip.with_effects([vfx.MultiplySpeed(speed_factor)])

        # Match any ElevenLabs MP3 starting with this clip_id
        matching_audio = sorted(ep_audio_dir.glob(f"{cid}_*.mp3"))
        if matching_audio:
            a_path = matching_audio[0]
            a_clip = AudioFileClip(str(a_path))
            open_resources.append(a_clip)

            # Give the viewer a brief beat before the voiceover starts
            start_t = vo_lead_in if (a_clip.duration + vo_lead_in <= v_clip.duration) else 0.0
            placed_audio = a_clip.with_start(start_t)
            v_clip = v_clip.with_audio(CompositeAudioClip([placed_audio]))
            print(f"[OK] {cid}: {v_clip.duration:.1f}s | synced {a_path.name} @ {start_t:.1f}s")
        else:
            print(f"[OK] {cid}: {v_clip.duration:.1f}s | video only")

        raw_items.append(v_clip)

    if not raw_items:
        raise RuntimeError(
            f"No video clips found in {ep_clips_dir}. "
            "Drop your Flow MP4s there named P1_C01.mp4, P1_C02.mp4, etc."
        )

    # Apply smooth crossfade transitions between clips and fade in/out on ends
    styled_clips = []
    for idx, clip in enumerate(raw_items):
        effects = []
        if idx == 0:
            effects.append(vfx.FadeIn(fade_sec))
        else:
            effects.append(vfx.CrossFadeIn(fade_sec))

        if idx == len(raw_items) - 1:
            effects.append(vfx.FadeOut(fade_sec))

        styled_clips.append(clip.with_effects(effects))

    final_video = concatenate_videoclips(
        styled_clips,
        padding=-fade_sec,
        method="compose",
    )
    out_path = out_dir / f"{episode}_roughcut.mp4"

    final_video.write_videofile(
        str(out_path),
        codec="libx264",
        audio_codec="aac",
        fps=24,
        logger="bar",
    )

    final_video.close()
    for res in open_resources:
        res.close()

    return out_path


if __name__ == "__main__":
    import sys

    if len(sys.argv) < 2:
        print("Usage: python src/timeline_assembler.py <path_to_manifest.json>")
        sys.exit(1)

    output = assemble_episode(sys.argv[1])
    print(f"\nExported smooth rough cut: {output}")
