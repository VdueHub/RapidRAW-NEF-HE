
#!/usr/bin/env bash

####
#
#   Builds and installs LibRaw-HE.
#
#   usage:
#       LibRaw-HE_build.sh <install-prefix>
#
#   Examples:
#       Linux: LibRaw-HE_build.sh "$HOME/.local"
#       macOS: LibRaw-HE_build.sh "$HOME/.local"
#
#   Assumes the following directory structure:
#
#   BASE/
#   ├── scripts/
#   │   └── LibRaw-HE_build.sh
#   ├── LibRaw-HE/
#   ├── DngLab-HE/
#   └── RapidRAW-HE/
#
#   BASE is resolved from the script's own file location.
#   The script can be launched from any working directory.
#
####

set -euo pipefail

if [[ $# -ne 1 ]]; then
    echo
    echo "Usage: $0 <install-prefix>"
    echo
    echo "Examples:"
    echo "  Linux: $0 \$HOME/.local"
    echo "  macOS: $0 \$HOME/.local"
    echo
    exit 1
fi

BASE="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"

SOURCE="$BASE/LibRaw-HE"
PREFIX="$1"

if [[ ! -d "$SOURCE" ]]; then
    echo "ERROR: LibRaw source directory not found:"
    echo "$SOURCE"
    exit 1
fi

cd "$SOURCE"

# Generate the configure script for GitHub source checkouts.
autoreconf --install

# Configure LibRaw.
./configure \
    --prefix="$PREFIX" \
    --disable-examples

# Build LibRaw.
make -j"$(nproc)"

# Install LibRaw.
if [[ "$PREFIX" == "/usr/local" || "$PREFIX" == /opt/* ]]; then
    sudo make install
    sudo ldconfig
else
    make install
fi

echo
echo "LibRaw-HE build and installation completed."
echo "Installation prefix: $PREFIX"
