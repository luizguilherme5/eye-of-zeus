#!/usr/bin/env python3
"""Validate the intentionally small Eye of Zeus package."""

from __future__ import annotations

import json
import re
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/eye-of-zeus/SKILL.md"


def main() -> None:
    manifest = json.loads((ROOT / ".codex-plugin/plugin.json").read_text())
    assert manifest["name"] == "eye-of-zeus"
    assert re.fullmatch(r"\d+\.\d+\.\d+", manifest["version"])
    assert manifest["skills"] == "./skills/"

    text = SKILL.read_text()
    assert "[TODO:" not in text
    assert re.search(r"(?m)^name: eye-of-zeus$", text)
    assert "Market → Requirements → UX → TDD → Code → Manual QA" in text
    assert len(text.split()) <= 1_200, "SKILL.md exceeded the 1,200-word budget"
    assert len(text.splitlines()) <= 140, "SKILL.md exceeded the 140-line budget"
    print("Eye of Zeus package valid")


if __name__ == "__main__":
    main()
