import json
from pathlib import Path


def process_insert(content, source, target, marker=None):
    if content in source:
        print(f"Insert: Content exists in: {target}")
        return

    if marker is None:
        print(f"Inserting content at beginning of: {target}")
        source = content + source
    else:
        if marker not in source:
            print(f"Insert: Marker not found in: {target}")
            return

        print(f"Inserting content after marker in: {target}")
        source = source.replace(marker, marker + "\n" + content, 1)

    target.write_text(source, encoding="utf-8")


def process_append(content, source, target):
    if content not in source:
        print(f"Append: Adding content to: {target}")
        target.write_text(source + content, encoding="utf-8")
    else:
        print(f"Append: Content already exists in: {target}")


def process_replace(marker, content, source, target):
    if marker not in source:
        print(f"Replace: Marker not found in: {target}")
        return

    if content in source:
        print(f"Replacement content already exists in: {target}")
        return

    print(f"Replacing content in: {target}")
    source = source.replace(marker, content, 1)
    target.write_text(source, encoding="utf-8")


def process_delete(marker, source, target):
    if marker not in source:
        print(f"Delete: Marker not found in: {target}")
        return

    print(f"Deleting content from: {target}")
    source = source.replace(marker, "", 1)
    target.write_text(source, encoding="utf-8")

import shutil


def process_copy(source, target):
    if target.exists():
        print(f"File already exists: {target}")
        return

    print(f"Copying {source} to {target}")
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)

    
CONFIG_DIR = Path(__file__).parent / "config"

config_files = sorted(CONFIG_DIR.glob("*.json"))


for config_file in config_files:
    print(f"Processing config: {config_file.name}")

    with config_file.open("r", encoding="utf-8") as file:
        config = json.load(file)

    for operation in config["operations"]:
        action = operation["action"]

        if action == "copy":
            source = (Path(__file__).resolve().parent / operation["source"]).resolve()
            target = (Path(__file__).resolve().parent / operation["target"]).resolve()
            process_copy(source, target)

        else:
            target = (Path(__file__).resolve().parent / config["target"]).resolve()
            source = target.read_text(encoding="utf-8")
            content = operation.get("content", "")

            if action == "insert":
                process_insert(
                    operation["content"],
                    source,
                    target,
                    operation.get("marker")
                )

            elif action == "append":
                process_append(content, source, target)
                source = target.read_text(encoding="utf-8")
    
            elif action == "replace":
                process_replace(
                    operation["marker"],
                    content,
                    source,
                    target
                )
                source = target.read_text(encoding="utf-8")

            elif action == "delete":
                process_delete(operation["marker"], source, target)
                source = target.read_text(encoding="utf-8")