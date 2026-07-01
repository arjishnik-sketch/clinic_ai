# Piper TTS Voice Models

Place downloaded voice files in this directory.

## Required Files (per voice)

```
models/piper/
├── en_US-lessac-medium.onnx
└── en_US-lessac-medium.onnx.json
```

## Download

```bash
# Option 1: Direct download
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx -P models/piper/
wget https://huggingface.co/rhasspy/piper-voices/resolve/main/en/en_US/lessac/medium/en_US-lessac-medium.onnx.json -P models/piper/

# Option 2: Browse all voices
# https://huggingface.co/rhasspy/piper-voices
```

## Install Piper Binary

```bash
# Linux x86_64
wget https://github.com/rhasspy/piper/releases/download/v1.2.0/piper_linux_x86_64.tar.gz
tar xf piper_linux_x86_64.tar.gz
sudo mv piper/piper /usr/local/bin/

# macOS (via Homebrew)
brew install piper-tts
```

## Available Hindi / Indic Voices

Piper has limited Indic language support. For Hindi:
- Check: https://huggingface.co/rhasspy/piper-voices (filter by language)
- Alternative for Indian English: `en_IN-*` voices if available
