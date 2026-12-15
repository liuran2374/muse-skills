# Understand a Video (frames + transcript)

Use when the user shares a video link (Bilibili, YouTube, etc.) and wants the
content understood — the speaker's statements, viewpoints, or what happens on
screen — not just title/metadata. Proven on Bilibili 2026-12-16.

## Route

1. Run the helper script; it downloads (≤480p), extracts one frame every
   30 s, extracts audio, and transcribes speech with faster-whisper `small`:

```text
python3 ~/workspace/custom-skills/video-understand/scripts/video_understand.py "<url>"
```

   - Default output dir: `~/workspace/video-understand/last`
     (`video.mp4`, `frames/fNNN.jpg`, `audio.wav`, `transcript.txt`).
   - `--frame-interval N` for denser/sparser frames (fast-cut videos: 10).
   - Transcription of a ~5 min video takes ~2 min on this VM; run with a
     generous `yield_ms` and let it background if needed.

2. Read `transcript.txt` in full. View a sample of frames with `muse.read`
   (first, middle, last, plus any where the transcript references visuals)
   to catch on-screen text/subtitles and scene changes.

3. Cross-check transcript against frame subtitles: whisper `small` makes
   homophone errors on names/terms （黎曼→一蠻， 莱文特→黛文特）. Correct
   using burned-in subtitles in frames; flag remaining uncertainty.

## Report

- Separate: what the video claims happened / the speaker's viewpoints /
  speculation. Attribute everything to the speaker; do not present video
  claims as verified facts. Say plainly if a claim is unverified.
- Note the visual form briefly (talking head, screen recording, etc.).

## Limits

- Bilibili public videos: works without login. Douyin/Xiaohongshu: anti-bot
  is strict, download usually fails without login state — say so plainly.
- Long videos: frame sampling + transcript only; fast details can be missed.
- Dependencies live in `~/workspace/bili-test/venv` (yt-dlp, faster-whisper).
  If missing: `python3 -m venv ~/workspace/bili-test/venv` then
  `venv/bin/pip install yt-dlp faster-whisper`. System pip is PEP 668 locked.
- faster-whisper's PyAV decode is broken in this env; the script feeds raw
  WAV samples instead — keep it that way.
