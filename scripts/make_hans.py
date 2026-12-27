#!/usr/bin/env python3
"""Generate the simplified Chinese files from the traditional Chinese ones.

    scripts/make_hans.py

Only the traditional files (`*.zh-hant.*`) are written by hand and kept in git.
Every one of them gets a `*.zh-hans.*` next to it, which git ignores. Run this
before building the site; the publishing workflow does the same.

Text between two `<!-- verbatim -->` marks stays in traditional characters:

    這個字寫作<!-- verbatim -->「裏」<!-- verbatim -->。

Needs OpenCC, either `pip install opencc` or the `opencc` command.
"""

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
FOLDERS = ("content", "i18n", "config/_default")
# languages.zh-hans.toml names the language itself, so it is written by hand.
BY_HAND = {"languages.zh-hant.toml"}

MARK = "<!-- verbatim -->"
KEPT = re.compile(rf"({re.escape(MARK)}.*?{re.escape(MARK)})", re.S)

# t2s works character by character; these words differ in mainland usage.
WORDS = {"选单": "菜单"}


def converter():
    try:
        from opencc import OpenCC
    except ImportError:
        return lambda text: subprocess.run(
            ["opencc", "-c", "t2s"], input=text, capture_output=True, text=True, check=True
        ).stdout
    return OpenCC("t2s").convert


def main() -> int:
    convert = converter()
    count = 0
    for folder in FOLDERS:
        for source in sorted((ROOT / folder).rglob("*.zh-hant.*")) + sorted(
            (ROOT / folder).glob("zh-hant.*")
        ):
            if source.name in BY_HAND:
                continue
            text = source.read_text(encoding="utf-8")
            if text.count(MARK) % 2:
                print(f"{source.relative_to(ROOT)}: unpaired {MARK}", file=sys.stderr)
                return 1
            parts = KEPT.split(text)
            parts[::2] = [convert(part) if part else "" for part in parts[::2]]
            result = "".join(parts)
            for old, new in WORDS.items():
                result = result.replace(old, new)
            target = source.with_name(source.name.replace("zh-hant", "zh-hans"))
            target.write_text(result, encoding="utf-8")
            count += 1
    print(f"{count} simplified Chinese files written")
    return 0


if __name__ == "__main__":
    sys.exit(main())
