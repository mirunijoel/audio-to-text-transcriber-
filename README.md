# Audio to Text Transcriber

A fast, offline audio transcription tool using **OpenAI's Whisper** model. Transcribe audio files to text completely locally without relying on cloud APIs.

## Features

✅ **Free & Open Source** - Uses OpenAI Whisper (no API costs)  
✅ **Offline Processing** - All transcription happens locally on your machine  
✅ **Multi-Language Support** - Automatically detects and transcribes 99+ languages  
✅ **Multiple Quality Levels** - Choose model size based on accuracy vs speed needs  
✅ **Timestamped Output** - Get segment-by-segment timestamps with transcriptions  
✅ **Multiple Audio Formats** - Supports `.m4a`, `.mp3`, `.wav`, `.mp4`, `.flac`, `.ogg`, and more  

## Requirements

- **Python 3.8+**
- **FFmpeg** (required for audio processing)

## Installation

### Step 1: Install FFmpeg

**Windows (using Chocolatey):**
```bash
choco install ffmpeg
```

**Windows (manual):**
1. Download from https://ffmpeg.org/download.html
2. Add the FFmpeg bin folder to your system PATH
3. Verify: `ffmpeg -version`

**macOS (using Homebrew):**
```bash
brew install ffmpeg
```

**Linux (Ubuntu/Debian):**
```bash
sudo apt-get install ffmpeg
```

### Step 2: Clone & Setup

```bash
git clone https://github.com/YOUR_USERNAME/audio-to-text-transcriber.git
cd audio-to-text-transcriber
```

### Step 3: Create Virtual Environment

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

## Usage

### Basic Usage

Transcribe an audio file using the default model:

```bash
python transcribe.py "path/to/your/audio.m4a"
```

### Advanced Options

**Use a different model (higher accuracy):**
```bash
python transcribe.py "path/to/your/audio.m4a" --model medium
```

**Force a specific language:**
```bash
python transcribe.py "path/to/your/audio.m4a" --language en
```

**Save transcript to a specific directory:**
```bash
python transcribe.py "path/to/your/audio.m4a" --output-dir "./transcripts"
```

**Combine options:**
```bash
python transcribe.py "path/to/your/audio.m4a" --model small --language sw --output-dir "./output"
```

## Model Comparison

| Model | Speed | Accuracy | Memory | Use Case |
|-------|-------|----------|--------|----------|
| `tiny` | ⚡⚡⚡ Fastest | ⭐⭐ | ~1GB | Quick drafts, testing |
| `base` | ⚡⚡ Fast | ⭐⭐⭐ | ~1GB | **Recommended default** |
| `small` | ⚡ Medium | ⭐⭐⭐⭐ | ~2GB | Good balance |
| `medium` | Slow | ⭐⭐⭐⭐⭐ | ~5GB | Professional use |
| `large` | ⚡ Very slow | ⭐⭐⭐⭐⭐ | ~10GB | Maximum accuracy |

**First run download times:**
- `tiny`: ~40 MB
- `base`: ~140 MB (default)
- `small`: ~466 MB
- `medium`: ~1.5 GB
- `large`: ~2.9 GB

Models are cached locally after the first download.

## Output Format

Transcripts are saved as `.txt` files with:
- Original audio file path
- Detected language
- Model used
- Transcription timestamp
- Full transcription text
- **Timestamped segments** (start/end times with text)

Example output:
```
Audio file: recordings/meeting.m4a
Language: en
Model: base
Transcribed: 2025-05-01 14:30:45
============================================================

This is a sample transcription...

============================================================
TIMESTAMPED SEGMENTS:
============================================================

[00:00 --> 00:05]  This is a sample transcription...
[00:05 --> 00:12]  And here's more content with timestamps...
```

## Supported Languages

Whisper supports **99+ languages** including:
- English (en)
- Spanish (es)
- French (fr)
- German (de)
- Chinese (zh)
- Japanese (ja)
- Swahili (sw)
- ...and many more!

For a full list, see [Whisper Language Codes](https://github.com/openai/whisper/blob/main/whisper/tokenizer.py)

## Troubleshooting

### FFmpeg not found
**Error:** `ffmpeg not found`
**Solution:** Install FFmpeg and ensure it's in your system PATH. Verify with `ffmpeg -version`

### Out of Memory
**Error:** `CUDA out of memory` or system freeze
**Solution:** Use a smaller model (e.g., `tiny` or `base` instead of `large`)

### Audio format not supported
**Solution:** Convert your audio to a supported format using FFmpeg:
```bash
ffmpeg -i input.wma -acodec libmp3lame -ab 192k output.mp3
```

### First run is slow
**Note:** The first time you use a model, it downloads (~40MB - 3GB depending on model). Subsequent runs use the cached version.

## Performance Tips

1. **Use the smallest model that meets your accuracy needs** - `base` is usually sufficient
2. **For batch processing** - Consider running transcriptions sequentially to avoid memory issues
3. **Monitor memory usage** - Use Task Manager (Windows) or `top` (Linux/macOS) while transcribing

## Technical Details

- **Built on:** [OpenAI Whisper](https://github.com/openai/whisper)
- **Language:** Python 3.8+
- **License:** MIT

## Contributing

Contributions welcome! Feel free to:
- Report bugs via issues
- Submit pull requests
- Suggest improvements

## License

This project is licensed under the MIT License - see the LICENSE file for details.

## Disclaimer

This tool is for personal use and learning. Respect copyright and privacy laws when transcribing audio content.

---

**Have questions?** Open an issue on GitHub!
