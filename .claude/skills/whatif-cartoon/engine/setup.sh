#!/bin/bash
# Run once: gets three.js, a small hidden browser, and the free voice.
set -e; cd "$(dirname "$0")"; command -v ffmpeg >/dev/null || { echo "please install ffmpeg first"; exit 1; }
[ -d node_modules/three ] || npm install --no-fund --no-audit three@0.188.0 playwright-core@1.66.1
[ -n "$CHROME_SHELL" ] || node node_modules/playwright-core/cli.js install chromium-headless-shell
command -v edge-tts >/dev/null || python3 -m pip install --user edge-tts numpy; echo "ready"
