#!/usr/bin/env bash

####
#
#   Runs the debug version of RapidRAW-HE.
#
#   - Starts the Vite frontend automatically.
#   - Stops the Vite process when RapidRAW exits.
#
#   Assumes the following directory structure:
#
#   BASE/
#   ├── scripts/
#   │   ├── RapidRAW-HE_release.sh
#   │   └── ...
#   └── RapidRAW/
#       ├── RapidRAW-HE/
#       ├── DngLab-HE/
#       ├── LibRaw-HE/
#       └── patcher/
#
#   BASE is resolved from the script's own file location.
#   Can be launched from any working directory.
#
####

set -euo pipefail

BASE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

PROJECT="$BASE/RapidRAW-HE"
APP="$PROJECT/src-tauri/target/release/RapidRAW"

export LIBRAW_HE_PREFIX="$HOME/.local"
export LD_LIBRARY_PATH="$HOME/.local/lib${LD_LIBRARY_PATH:+:$LD_LIBRARY_PATH}"

cd "$PROJECT"

# Start Vite frontend
npm run dev -- --host 127.0.0.1 &
VITE_PID=$!

cleanup() {
    kill "$VITE_PID" 2>/dev/null || true
    wait "$VITE_PID" 2>/dev/null || true
}

trap cleanup EXIT INT TERM

# Wait for Vite to become available
until curl -fsS http://127.0.0.1:1420/ >/dev/null; do
    sleep 1
done

# Launch RapidRAW debug build
"$APP"
