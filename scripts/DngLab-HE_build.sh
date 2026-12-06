
#!/usr/bin/env bash

####
#   
#   Builds DngLab-HE debug or release with feature nikon-he
#
#   usage: DngLab-HE_build.sh [debug|release]
#
#   assumes the following structure:
#
#   BASE/
#   ├── scripts/
#   │   ├── DngLab-HE_build.sh
#   │   └── ...
#   ├── DngLab-HE/
#   ├── RapidRAW-HE/
#   ├── LibRaw-HE/
#   └── patcher/
#
#   BASE is resolved from the script's own file location.
#   The script can be launched from any working directory.
#
####

set -euo pipefail

BASE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

export LIBRAW_HE_PREFIX="$HOME/.local"

cd "$BASE/DngLab-HE"

if [[ "${1:-}" == "release" ]]; then
    cargo build --release --features nikon-he
elif [[ "${1:-}" == "debug" ]]; then
    cargo build --features nikon-he
else
    echo "Usage: $0 [debug|release]"
    exit 1
fi
