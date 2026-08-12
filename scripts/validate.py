#!/usr/bin/env python3
"""Validate the DawnVision Editorial repository without third-party packages."""

from __future__ import annotations

import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
REQUIRED = (
    Path("theme.json"),
    Path("src/tokens.css"),
    Path("src/tokens.json"),
    Path("src/theme.css"),
    Path("docs/THEME.md"),
    Path("docs/THEME.zh-CN.md"),
    Path("preview/index.html"),
    Path("README.md"),
    Path("LICENSE"),
    Path("THIRD_PARTY_NOTICES.md"),
)
PUBLIC_TEXT = (
    Path("theme.json"),
    Path("README.md"),
    Path("AGENTS.md"),
    Path("docs/THEME.md"),
    Path("docs/THEME.zh-CN.md"),
    Path("preview/index.html"),
    Path("src/tokens.css"),
    Path("src/tokens.json"),
    Path("src/theme.css"),
)


class PreviewParser(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.ids: set[str] = set()
        self.internal_links: list[str] = []
        self.inline_styles: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if element_id := values.get("id"):
            self.ids.add(element_id)
        if (href := values.get("href")) and href.startswith("#") and len(href) > 1:
            self.internal_links.append(href[1:])
        if "style" in values:
            self.inline_styles.append(tag)


def read_text(path: Path) -> str:
    text = (ROOT / path).read_text(encoding="utf-8")
    if "\ufffd" in text:
        raise ValueError(f"{path}: contains replacement characters")
    return text


def fail(errors: list[str], message: str) -> None:
    errors.append(message)


def main() -> int:
    errors: list[str] = []
    for relative in REQUIRED:
        if not (ROOT / relative).is_file():
            fail(errors, f"missing required file: {relative}")

    if errors:
        print("\n".join(errors), file=sys.stderr)
        return 1

    manifest = json.loads(read_text(Path("theme.json")))
    tokens = json.loads(read_text(Path("src/tokens.json")))
    version = manifest.get("version")
    if not re.fullmatch(r"\d+\.\d+\.\d+(?:-[0-9A-Za-z.-]+)?", str(version)):
        fail(errors, "theme.json: version must use semantic versioning, optionally with a prerelease suffix")
    if tokens.get("theme", {}).get("version") != version:
        fail(errors, "src/tokens.json: theme version does not match theme.json")

    tokens_css = read_text(Path("src/tokens.css"))
    theme_css = read_text(Path("src/theme.css"))
    theme_guide = read_text(Path("docs/THEME.md"))
    theme_guide_zh_cn = read_text(Path("docs/THEME.zh-CN.md"))
    preview = read_text(Path("preview/index.html"))

    if f"Theme v{version}" not in tokens_css:
        fail(errors, "src/tokens.css: version header does not match theme.json")
    if f"Theme version: `{version}`" not in theme_guide:
        fail(errors, "docs/THEME.md: version does not match theme.json")
    if f"主题版本：`{version}`" not in theme_guide_zh_cn:
        fail(errors, "docs/THEME.zh-CN.md: version does not match theme.json")
    for contract in ("## 1. 设计意图", "## 11. 如何使用", "### 11.3 接入已有设计系统", "### 11.4 交给 Agent 使用", "## 13. 验证记录"):
        if contract not in theme_guide_zh_cn:
            fail(errors, f"docs/THEME.zh-CN.md: missing localized contract {contract!r}")
    if '@import "./tokens.css";' not in theme_css:
        fail(errors, "src/theme.css: must import ./tokens.css")
    if '../src/theme.css' not in preview:
        fail(errors, "preview/index.html: must load ../src/theme.css")
    if theme_css.count("{") != theme_css.count("}"):
        fail(errors, "src/theme.css: unbalanced braces")
    for contract in (
        ".dve-theme .dve-button",
        ".dve-filter",
        ".dve-select__icon",
        "padding: var(--dve-space-2) var(--dve-space-12) var(--dve-space-2) var(--dve-space-4)",
    ):
        if contract not in theme_css:
            fail(errors, f"src/theme.css: missing component contract {contract!r}")

    parser = PreviewParser()
    parser.feed(preview)
    if parser.inline_styles:
        fail(errors, "preview/index.html: inline style attributes are not allowed")
    missing_anchors = sorted(set(parser.internal_links) - parser.ids)
    if missing_anchors:
        fail(errors, "preview/index.html: missing anchors " + ", ".join(missing_anchors))

    forbidden = (
        "assets/themes/dawnvision-editorial",
        "examples/dawnvision-editorial-preview.html",
    )
    local_path = re.compile(r"(?<![A-Za-z])[A-Za-z]:[\\\\/]")
    for relative in PUBLIC_TEXT:
        text = read_text(relative)
        for marker in forbidden:
            if marker in text:
                fail(errors, f"{relative}: contains private or obsolete path {marker!r}")
        if local_path.search(text):
            fail(errors, f"{relative}: contains a local drive path")

    if errors:
        print("Validation failed:", file=sys.stderr)
        for error in errors:
            print(f"- {error}", file=sys.stderr)
        return 1

    print(f"DawnVision Editorial {version}: validation passed")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
