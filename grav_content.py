"""Read-only inventory of Markdown pages under a Grav pages directory."""
import argparse
import json
import re
from pathlib import Path

import yaml


def slug(name):
    name = re.sub(r"^\d+\.", "", name)
    name = re.sub(r"[^\w\s-]", "", name.lower())
    return re.sub(r"[\s_-]+", "-", name).strip("-")


def metadata(text):
    lines = text.splitlines()
    if not lines or lines[0].strip() != "---":
        return {}
    for i, line in enumerate(lines[1:], 1):
        if line.strip() == "---":
            result = yaml.safe_load("\n".join(lines[1:i]))
            if result is None:
                return {}
            if not isinstance(result, dict):
                raise ValueError("Expected a mapping in front matter")
            return result
    raise ValueError("Unclosed front matter")


def inventory(root):
    root = Path(root)
    if not root.is_dir():
        raise ValueError("Expected a pages directory")
    pages = []
    for path in sorted(root.rglob("*.md")):
        relative = path.relative_to(root)
        if any(part.startswith(".") for part in relative.parts):
            continue
        if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(root.resolve()):
            continue
        try:
            meta = metadata(path.read_text(encoding="utf-8-sig"))
            parts = [slug(part) for part in relative.parent.parts]
            if "slug" in meta:
                if not isinstance(meta["slug"], str) or not parts:
                    raise ValueError("Expected a slug string on a non-root page")
                parts[-1] = slug(meta["slug"])
            if "" in parts:
                raise ValueError("Empty route segment")
        except (ValueError, yaml.YAMLError) as exc:
            raise ValueError(f"{relative}: invalid front matter or route") from exc
        pages.append(dict(path=relative.as_posix(), route="/" + "/".join(parts),
                          title=str(meta.get("title", "")), published=meta.get("published") is not False))
    return pages


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("pages", type=Path)
    args = parser.parse_args()
    try:
        pages = inventory(args.pages)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print(json.dumps(pages, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
