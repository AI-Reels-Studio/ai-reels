#!/bin/bash
# One-time setup in a fresh session: python deps, Kokoro voice model, fonts, sound kit.
set -e
cd "$(dirname "$0")"
pip install -q --break-system-packages kokoro-onnx soundfile cairosvg pillow numpy scipy >/dev/null 2>&1 || pip install -q --break-system-packages kokoro-onnx soundfile cairosvg pillow numpy scipy
mkdir -p models
[ -s models/kokoro-v1.0.onnx ] || curl -sSL -o models/kokoro-v1.0.onnx https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
[ -s models/voices-v1.0.bin ] || curl -sSL -o models/voices-v1.0.bin https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
mkdir -p ~/.fonts
[ -s ~/.fonts/DancingScript.ttf ] || curl -sSL -o ~/.fonts/DancingScript.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/dancingscript/DancingScript%5Bwght%5D.ttf"
if ! fc-list | grep -qi poppins; then
  curl -sSL -o ~/.fonts/Poppins-Bold.ttf "https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-Bold.ttf"
fi
mkdir -p /usr/share/fonts/truetype/google-fonts && cp ~/.fonts/Poppins-Bold.ttf /usr/share/fonts/truetype/google-fonts/ 2>/dev/null || true
fc-cache -f >/dev/null
(cd engine && python3 sfx.py && python3 -c "import music; music.make_sting('kit/sting.wav')")
echo "setup ok"
