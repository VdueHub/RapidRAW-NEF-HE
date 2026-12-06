
#!/usr/bin/env bash

####
#   
#   Builds RapidRAW-HE debug or release
#
#   usage: RapidRAW-HE_build [debug|release]
#
#   assumes the following structure:
#
#   BASE/
#   ├── scripts/
#   │   ├── RapidRAW-HE_build.sh
#   │   └── ...
#   └── RapidRAW/
#       ├── RapidRAW-HE/
#       ├── DngLab-HE/
#       ├── LibRaw-HE/
#       └── patcher/
#
#   BASE is resolved from the script's own file location.
#   The script can be launched from any working directory.
#
####

set -euo pipefail

BASE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

export LIBRAW_HE_PREFIX="$HOME/.local"

cd "$BASE/RapidRAW-HE/src-tauri"

if [[ "${1:-}" == "release" ]]; then
    cargo build --release
elif [[ "${1:-}" == "debug" ]]; then
    cargo build
else
    echo "Usage: $0 [debug|release]"
    exit 1
fi
