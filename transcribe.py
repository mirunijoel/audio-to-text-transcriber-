"""
Audio to Text Transcriber using OpenAI Whisper (FREE & LOCAL)
=============================================================
SETUP (one time only):
  pip install openai-whisper
  # Also needs ffmpeg: https://ffmpeg.org/download.html

USAGE:
  python transcribe.py your_audio.m4a
  python transcribe.py your_audio.m4a --model medium   # more accurate
  python transcribe.py your_audio.m4a --language en    # force language

Models (quality vs speed tradeoff):
  tiny   - fastest, least accurate
  base   - good balance (default)
  small  - better accuracy
  medium - very accurate, slower
  large  - best quality, needs 10GB RAM 
"""

import whisper
import sys
import os
import argparse
from datetime import datetime

def transcribe(audio_path, model_name="base", language=None, output_dir=None):
    print(f"[*] Loading Whisper model: {model_name} ...")
    model = whisper.load_model(model_name)

    print(f"[*] Transcribing: {audio_path}")
    print("    This may take a few minutes for long recordings...\n")

    options = {}
    if language:
        options["language"] = language

    result = model.transcribe(audio_path, **options)

    text = result["text"].strip()
    detected_lang = result.get("language", "unknown")

    print(f"[✓] Detected language: {detected_lang}")
    print(f"[✓] Transcription complete!\n")
    print("=" * 60)
    print(text)
    print("=" * 60)

    # Save to file
    base_name = os.path.splitext(os.path.basename(audio_path))[0]
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    out_dir = output_dir or os.path.dirname(audio_path) or "."
    out_file = os.path.join(out_dir, f"{base_name}_transcript_{timestamp}.txt")

    with open(out_file, "w", encoding="utf-8") as f:
        f.write(f"Audio file: {audio_path}\n")
        f.write(f"Language: {detected_lang}\n")
        f.write(f"Model: {model_name}\n")
        f.write(f"Transcribed: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
        f.write("=" * 60 + "\n\n")
        f.write(text)

        # Also write timestamped segments if available
        if "segments" in result:
            f.write("\n\n" + "=" * 60 + "\n")
            f.write("TIMESTAMPED SEGMENTS:\n")
            f.write("=" * 60 + "\n\n")
            for seg in result["segments"]:
                start = int(seg["start"])
                end = int(seg["end"])
                mins_s, secs_s = divmod(start, 60)
                mins_e, secs_e = divmod(end, 60)
                f.write(f"[{mins_s:02d}:{secs_s:02d} --> {mins_e:02d}:{secs_e:02d}]  {seg['text'].strip()}\n")

    print(f"\n[✓] Saved to: {out_file}")
    return text

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Transcribe audio to text using Whisper")
    parser.add_argument("audio", help="Path to audio file (.m4a, .mp3, .wav, .mp4, etc.)")
    parser.add_argument("--model", default="base", choices=["tiny","base","small","medium","large"],
                        help="Whisper model size (default: base)")
    parser.add_argument("--language", default=None,
                        help="Language code e.g. 'en', 'sw' for Swahili (auto-detect if omitted)")
    parser.add_argument("--output-dir", default=None,
                        help="Directory to save transcript (default: same as audio file)")
    args = parser.parse_args()

    if not os.path.exists(args.audio):
        print(f"[!] File not found: {args.audio}")
        sys.exit(1)

    transcribe(args.audio, model_name=args.model, language=args.language, output_dir=args.output_dir)
