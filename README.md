# Apply NEF HE/HE★ file support to RapidRAW

The following source projects are modified to enable NEF HE/HE★ support:

- RapidRAW
- DngLab library
- LibRaw library

The included patcher and build scripts automate cloning, patching, and building these source repositories on a local PC.

You need an empty base or working directory and must perform the appropriate steps using terminal commands.

The scripts establish the required folder structure within the working directory.

It is good practice to use a dedicated working directory, for example `~/Developer`.

This document guides you from cloning the repositories through compiling to a ready-to-install application. Basic knowledge of terminal commands is required.

## Prerequisites

The following tools are required:

- Git
- Python 3
- Node.js and npm
- Rust and Cargo
- C/C++ compiler and build tools
- RPM build tools (Linux only)

## 1. Clone this repository

In the terminal, change into your working directory. Then execute:

```bash
git clone https://github.com/VdueHub/RapidRAW-NEF-HE.git
```

The following folder structure will be established:

```text
RapidRAW/
├── scripts/
│   ├── LibRaw-HE_build.sh
│   ├── DngLab-HE_build.sh
│   ├── RapidRAW-HE_build.sh
│   └── RapidRAW-HE_release.sh
├── patcher/
│   ├── patcher.py
│   ├── config/
│   └── ext/
├── LibRaw-HE/
├── DngLab-HE/
└── RapidRAW-HE/
```

The `RapidRAW` directory is the project base directory (BASE). All subsequent commands and scripts use this directory as their reference point.

## 2. LibRaw

The required LibRaw version is retrieved from Git. It acts as the decoder and supports NEF HE/HE★ formats.

The library is compiled and installed locally using the following script:

```bash
scripts/LibRaw-HE_build.sh "$HOME/.local"
```

This script compiles the contents of `LibRaw-HE` and installs the library in `$HOME/.local`.

This command is used on both Linux and macOS.

## 3. Patcher

Before compiling DngLab and RapidRAW, we need to apply the required software patches.

Run:

```bash
python3 patcher/patcher.py
```

The patcher processes the source code using search-and-replace and copy operations.

If you are interested in the details, see `patcher/config/*.json` to examine which files are affected and how they are modified.

## 4. DngLab

After compiling LibRaw and applying the patches, DngLab can be compiled.

Use the following command to build the release version:

```bash
scripts/DngLab-HE_build.sh release
```

## 5. RapidRAW

After completing the previous steps, RapidRAW is ready to be compiled.

First, change into the `RapidRAW-HE` directory:

```bash
cd RapidRAW-HE
```

Install the required npm packages:

```bash
npm install
```

Upon completion, RapidRAW can be compiled.

### Linux

Build RapidRAW against LibRaw and DngLab with the required `nikon-he` feature enabled:

```bash
bash ../scripts/RapidRAW-HE_build.sh release
```

Upon completion, build the RPM release package:

```bash
export LIBRAW_HE_PREFIX="$HOME/.local"
npm run tauri build -- --bundles rpm
```

Install the RPM as follows:

```bash
sudo dnf install src-tauri/target/release/bundle/rpm/*.rpm
```

Success! RapidRAW should now appear in your application menu with its application icon.

### macOS

Build RapidRAW against LibRaw and DngLab with the required `nikon-he` feature enabled:

```bash
bash ../scripts/RapidRAW-HE_build.sh release
```

To create a macOS application bundle (`.app`), run:

```bash
export LIBRAW_HE_PREFIX="$HOME/.local"
npm run tauri build -- --bundles app
```

Upon completion, the application bundle should be generated in:

```text
src-tauri/target/release/bundle/macos/
```

To generate a DMG installer, run:

```bash
export LIBRAW_HE_PREFIX="$HOME/.local"
npm run tauri build -- --bundles dmg
```

The DMG should be generated in:

```text
src-tauri/target/release/bundle/dmg/
```

### Windows

To follow.



## Disclaimer

Nikon is a registered trademark of Nikon Corporation. NEF HE/HE★ is a proprietary file format developed by Nikon.

This project is an independent, community-developed effort and is not affiliated with, endorsed by, sponsored by, or supported by Nikon Corporation in any way.

All trademarks and product names mentioned remain the property of their respective owners.

**Use, compile, and install this software at your own risk.**

The software is provided "AS IS", without warranties of any kind, including warranties of reliability, accuracy, or fitness for a particular purpose.

Always keep backups of your original files. The developers accept no liability for data loss, damage to hardware or software, or any direct or indirect damages resulting from the use of this software, to the extent permitted by applicable law.

## License

The patcher and accompanying build scripts are released as open-source software under the MIT License. You are free to use, modify, and redistribute them in accordance with the terms of that license.

This permission applies only to the patcher and build scripts, not to the RapidRAW, DngLab, or LibRaw source code or their respective licenses.