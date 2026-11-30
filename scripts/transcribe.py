#!/usr/bin/env python3
"""Transcribe a call recording locally with faster-whisper.

Usage:
    python transcribe.py <audio-or-video-file> [--out transcript.md] [--model small] [--language en]

Works with .mp4, .m4a, .mp3, .wav and most other formats (decoding is done by
PyAV, bundled with faster-whisper, so ffmpeg is not required). Everything runs
on this machine: the audio is never sent to an outside service. The first run
downloads the chosen Whisper model (~480 MB for "small") from Hugging Face.

Output is Markdown with one timestamped line per segment, e.g.
    [00:05:49] Hey there!
Speakers are not identified; read the transcript in context to tell the CSM
from the customer.

Install once:  pip install faster-whisper
"""
import argparse
import sys
import time
from pathlib import Path


def ts(seconds: float) -> str:
    s = int(seconds)
    return f"{s // 3600:02d}:{s % 3600 // 60:02d}:{s % 60:02d}"


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("media", type=Path)
    p.add_argument("--out", type=Path, help="output file (default: <media>.transcript.md)")
    p.add_argument("--model", default="small", help="tiny | base | small | medium | large-v3 (default: small)")
    p.add_argument("--language", default=None, help="e.g. en, es; default: auto-detect")
    a = p.parse_args()

    try:
        from faster_whisper import WhisperModel
    except ImportError:
        print("faster-whisper is not installed. Run: pip install faster-whisper", file=sys.stderr)
        return 2
    if not a.media.is_file():
        print(f"File not found: {a.media}", file=sys.stderr)
        return 2

    out = a.out or a.media.with_suffix(".transcript.md")
    start = time.time()
    model = WhisperModel(a.model, device="cpu", compute_type="int8")
    segments, info = model.transcribe(str(a.media), language=a.language, vad_filter=True)

    lines = [f"# Transcript of {a.media.name}",
             f"Language: {info.language} · Duration: {ts(info.duration)} · Model: {a.model} (local Whisper; speakers not identified)",
             ""]
    for seg in segments:
        text = seg.text.strip()
        if text:
            lines.append(f"[{ts(seg.start)}] {text}")
            print(lines[-1], flush=True)

    # Flag recordings where the audio track dropped out (e.g. muted mic, wrong audio source).
    try:
        import numpy as np
        from faster_whisper.audio import decode_audio
        audio = decode_audio(str(a.media), sampling_rate=16000)
        minute = 16000 * 60
        silent = sum(1 for i in range(0, len(audio), minute) if np.max(np.abs(audio[i:i + minute])) < 1e-4)
        total = max(1, -(-len(audio) // minute))
        if silent / total > 0.25:
            warn = (f"WARNING: {silent} of {total} minutes of this recording have no audio signal at all. "
                    "The audio track likely dropped out; the transcript will be incomplete.")
            lines.insert(2, f"**{warn}**")
            print(warn, file=sys.stderr)
    except Exception as e:  # the check is best-effort
        print(f"(silence check skipped: {e})", file=sys.stderr)

    out.write_text("\n".join(lines) + "\n")
    print(f"\nWrote {out} ({len(lines) - 3} segments) in {time.time() - start:.0f}s", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
