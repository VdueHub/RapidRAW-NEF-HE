
#!/usr/bin/env python3

####
#
#   Clones or updates source trees:
#   - RapidRAW
#   - DngLab
#   - LibRaw
#
#   Cross-platform compatible:
#   - Linux
#   - macOS
#   - Windows
#
#   Prerequisites:
#   - Python 3 is installed
#   - Git is installed and available in PATH
#
#   Directory layout:
#   - Place this script in: BASE/scripts/
#   - BASE is the parent directory containing scripts/
#   - Example: ~/Developer/RapidRAW/scripts/RapidRAW-HE_clone.py
#
#   Creates the following folder structure:
#   BASE/
#   ├── RapidRAW-HE/
#   ├── DngLab-HE/
#   ├── LibRaw-HE/
#   ├── patcher/
#   └── scripts/
#
#   Updates:
#   - Change the "revision" value in the SOURCES list.
#   - Run the script again.
#
#   WARNING:
#   - Existing Git checkouts undergo a hard reset before updating.
#   - All local modifications to tracked files are discarded.
#   - Untracked files are not removed.
#
####

from pathlib import Path
import subprocess
import sys

BASE = Path(__file__).resolve().parent.parent
PROJECT_DIR = BASE

SOURCES = [
    {
        "name": "RapidRAW",
        "url": "https://github.com/CyberTimon/RapidRAW.git",
        "destination": PROJECT_DIR / "RapidRAW-HE",
        "revision": "v1.7.2",
    },
    {
        "name": "DngLab",
        "url": "https://github.com/dnglab/dnglab.git",
        "destination": PROJECT_DIR / "DngLab-HE",
        "revision": "e3f7cded75f550efe4432ec99080464952d5bb16",
    },
    {
        "name": "LibRaw",
        "url": "https://github.com/LibRaw/LibRaw.git",
        "destination": PROJECT_DIR / "LibRaw-HE",
        "revision": "0961df9b2e8d20b5c8da1dfbc2e8d3960ad07228",
    },
]


def fail(message):
    print(f"\nERROR: {message}", file=sys.stderr)
    raise SystemExit(1)


def main():
    print(f"Target directory: {PROJECT_DIR}")
    PROJECT_DIR.mkdir(parents=True, exist_ok=True)

    for source in SOURCES:
        name = source["name"]
        destination = source["destination"]
        revision = source["revision"]

        if destination.exists():
            if not destination.is_dir():
                fail(f"{name} destination is not a directory:\n{destination}")

            if (destination / ".git").is_dir():
                print(f"\nUpdating {name}...")
                try:
                    subprocess.run(
                        ["git", "-C", str(destination), "fetch", "--tags", "origin"],
                        check=True,
                    )

                    # Hard Reset: discards all local modifications
                    subprocess.run(
                        ["git", "-C", str(destination), "reset", "--hard"],
                        check=True,
                    )

                    subprocess.run(
                        ["git", "-C", str(destination), "checkout", "--detach", revision],
                        check=True,
                    )

                except subprocess.CalledProcessError as exc:
                    fail(f"{name} update failed (exit {exc.returncode}).")

                print(f"{name} updated to {revision}: {destination}")
                continue

            if any(destination.iterdir()):
                fail(
                    f"{name} destination is not empty and is not a Git checkout:\n"
                    f"{destination}"
                )

        print(f"\nCloning {name}...")

        try:
            subprocess.run(
                ["git", "clone", source["url"], str(destination)],
                check=True,
            )

            subprocess.run(
                ["git", "-C", str(destination), "checkout", "--detach", revision],
                check=True,
            )

        except subprocess.CalledProcessError as exc:
            fail(f"{name} cloning or checkout failed (exit {exc.returncode}).")

        print(f"{name} ready: {destination}")

    print("\nAll source trees are ready.")


if __name__ == "__main__":
    main()
