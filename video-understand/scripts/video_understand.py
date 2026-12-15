#!/usr/bin/env python3
"""Download a video, extract frames + audio, transcribe speech.

Usage: video_understand.py <url> [--out DIR] [--frame-interval SECONDS]

Outputs in DIR: video.mp4, frames/fNNN.jpg, audio.wav, transcript.txt
Prints a summary line with duration, frame count, transcript path.
Requires: yt-dlp, faster-whisper (in the bili-test venv), ffmpeg.
"""
import argparse, os, subprocess, sys, wave

VENV = os.path.expanduser("~/workspace/bili-test/venv/bin/python")
YTDLP = os.path.expanduser("~/workspace/bili-test/venv/bin/yt-dlp")


def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stdout[-2000:] + r.stderr[-2000:])
        raise SystemExit(f"command failed: {' '.join(cmd[:3])}...")
    return r.stdout


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("url")
    ap.add_argument("--out", default=os.path.expanduser("~/workspace/video-understand/last"))
    ap.add_argument("--frame-interval", type=int, default=30)
    args = ap.parse_args()
    os.makedirs(os.path.join(args.out, "frames"), exist_ok=True)
    video = os.path.join(args.out, "video.mp4")
    if os.path.exists(video):
        os.remove(video)

    # 1. Download (<=480p is enough for frames + audio)
    run([YTDLP, "--socket-timeout", "60", "--retries", "5",
         "-f", "bv*[height<=480]+ba/b[height<=480]/b",
         "--merge-output-format", "mp4", "-o", video, args.url])

    dur = float(run(["ffprobe", "-v", "error", "-show_entries",
                     "format=duration", "-of", "csv=p=0", video]).strip())

    # 2. Frames
    run(["ffmpeg", "-v", "error", "-y", "-i", video,
         "-vf", f"fps=1/{args.frame_interval},scale=640:-1",
         os.path.join(args.out, "frames", "f%03d.jpg")])
    frames = sorted(os.listdir(os.path.join(args.out, "frames")))

    # 3. Audio -> wav 16k mono
    audio = os.path.join(args.out, "audio.wav")
    run(["ffmpeg", "-v", "error", "-y", "-i", video,
         "-vn", "-ac", "1", "-ar", "16000", audio])

    # 4. Transcribe with faster-whisper (feed raw samples; PyAV decode is broken)
    code = f"""
import wave, numpy as np
from faster_whisper import WhisperModel
w = wave.open({audio!r})
data = w.readframes(w.getnframes())
samples = np.frombuffer(data, dtype=np.int16).astype(np.float32) / 32768.0
m = WhisperModel('small', device='cpu', compute_type='int8')
segs, info = m.transcribe(samples, language='zh', vad_filter=True)
with open({os.path.join(args.out, 'transcript.txt')!r}, 'w') as f:
    for s in segs:
        f.write(f'[{{s.start:06.1f}}-{{s.end:06.1f}}] {{s.text}}\\n')
print('transcribed')
"""
    run([VENV, "-c", code])

    print(f"duration={dur:.0f}s frames={len(frames)} out={args.out}")
    print(f"transcript={os.path.join(args.out, 'transcript.txt')}")
    print(f"frames_dir={os.path.join(args.out, 'frames')}")


if __name__ == "__main__":
    main()
