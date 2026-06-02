#!/usr/bin/env python3
"""Render docs/prd.md → docs/prd/index.html (single source of truth for PRD body)."""

from __future__ import annotations

import re
import sys
from html import escape
from pathlib import Path

try:
    import markdown
except ImportError:
    print("ERROR: pip install -r scripts/requirements-docs.txt", file=sys.stderr)
    sys.exit(1)

ROOT = Path(__file__).resolve().parent.parent
MD_PATH = ROOT / "docs" / "prd.md"
OUT_PATH = ROOT / "docs" / "prd" / "index.html"

TOC_LINK = re.compile(r"^\s*[-]?\s*(?:\d+\.\s*)?\[([^\]]+)\]\((#[^)]+)\)\s*$")
META_ROW = re.compile(r"^\|\s*(.+?)\s*\|\s*(.+?)\s*\|$")
IMG_TAG = re.compile(r'<p><img alt="([^"]*)" src="([^"]*)"\s*/?\></p>')
WIRE_FRAME_P = re.compile(r"<p>界面参考：")


def strip_toc_number(text: str) -> str:
    return re.sub(r"^\d+(?:\.\d+)?\s*", "", text.strip())


def parse_meta_table(lines: list[str]) -> tuple[str, dict[str, str]]:
    title = lines[0].lstrip("# ").strip()
    meta: dict[str, str] = {}
    for line in lines[1:]:
        if not line.strip():
            continue
        if not line.startswith("|"):
            break
        if re.match(r"^\|[-:\s|]+\|$", line):
            continue
        m = META_ROW.match(line)
        if m:
            key, val = m.group(1).strip(), m.group(2).strip()
            if key != "字段":
                meta[key] = val
    return title, meta


def parse_toc(lines: list[str]) -> list[dict]:
    """Parse markdown TOC lines into nested structure for <ol>."""
    items: list[dict] = []
    stack: list[dict] = []

    for line in lines:
        if not line.strip() or line.startswith("#"):
            continue
        m = TOC_LINK.match(line)
        if not m:
            continue
        label, anchor = strip_toc_number(m.group(1)), m.group(2)
        indent = len(line) - len(line.lstrip())
        node = {"label": label, "anchor": anchor, "children": []}

        if indent >= 2 and stack:
            stack[-1]["children"].append(node)
        else:
            items.append(node)
            stack = [node]

    return items


def render_toc_items(items: list[dict]) -> str:
    parts: list[str] = []
    for item in items:
        parts.append(f'<li><a href="{escape(item["anchor"])}">{escape(item["label"])}</a>')
        if item["children"]:
            parts.append("<ol>")
            parts.append(render_toc_items(item["children"]))
            parts.append("</ol>")
        parts.append("</li>")
    return "\n        ".join(parts)


def render_toc_nav(toc_lines: list[str]) -> str:
    items = parse_toc(toc_lines)
    inner = render_toc_items(items)
    return f"""    <nav class="toc" aria-label="目录">
      <h2>目录</h2>
      <ol>
        {inner}
      </ol>
    </nav>"""


def render_meta_dl(meta: dict[str, str]) -> str:
    rows = "".join(f"\n        <dt>{escape(k)}</dt><dd>{escape(v)}</dd>" for k, v in meta.items())
    return f"""      <dl class="meta">{rows}
      </dl>"""


def fix_paths(html: str) -> str:
    html = html.replace('src="./diagrams/', 'src="/diagrams/')
    html = html.replace('href="./diagrams/', 'href="/diagrams/')
    html = html.replace('href="./prd/', 'href="/prd/')
    html = html.replace('href="../prd/', 'href="/prd/')
    return html


def wrap_figures(html: str) -> str:
    def repl(m: re.Match[str]) -> str:
        alt, src = m.group(1), m.group(2)
        return f'<figure><img src="{src}" alt="{alt}" /><figcaption>{alt}</figcaption></figure>'

    return IMG_TAG.sub(repl, html)


def tag_wireframe_ref(html: str) -> str:
    return WIRE_FRAME_P.sub('<p class="wireframe-ref">界面参考：', html)


def preprocess_anchors(md: str) -> str:
    """Attach {#id} to the heading that follows each <a id> anchor."""
    return re.sub(
        r'<a id="([^"]+)"></a>\s*\n(#{2,3}\s.+)',
        r"\2 {#\1}",
        md,
    )


def md_to_html(body: str) -> str:
    body = preprocess_anchors(body)
    html = markdown.markdown(
        body,
        extensions=[
            "tables",
            "fenced_code",
            "markdown.extensions.md_in_html",
            "markdown.extensions.attr_list",
        ],
        output_format="html5",
    )
    html = fix_paths(html)
    html = wrap_figures(html)
    html = tag_wireframe_ref(html)
    return html


def split_prd(content: str) -> tuple[str, dict[str, str], list[str], str]:
    lines = content.splitlines()
    title, meta = parse_meta_table(lines)

    toc_start = toc_end = None
    for i, line in enumerate(lines):
        if line.strip() == "## 目录":
            toc_start = i + 1
        elif toc_start is not None and line.startswith("<a id="):
            toc_end = i
            break

    if toc_start is None or toc_end is None:
        raise ValueError("Could not find ## 目录 or body start in prd.md")

    toc_lines = lines[toc_start:toc_end]
    body = "\n".join(lines[toc_end:]).strip() + "\n"
    return title, meta, toc_lines, body


def render_page(title: str, meta: dict[str, str], toc_lines: list[str], body_md: str) -> str:
    toc_html = render_toc_nav(toc_lines)
    meta_html = render_meta_dl(meta)
    body_html = md_to_html(body_md)

    return f"""<!DOCTYPE html>
<!-- AUTO-GENERATED from docs/prd.md by scripts/render-prd.py — DO NOT EDIT -->
<html lang="zh-CN">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{escape(title)}</title>
  <link rel="stylesheet" href="/prd/doc.css" />
</head>
<body>
  <article class="doc">
    <header class="doc-header">
      <h1>{escape(title)}</h1>
{meta_html}
    </header>

{toc_html}

    <div class="doc-body">
{body_html}    </div>
  </article>
</body>
</html>
"""


def main() -> None:
    content = MD_PATH.read_text(encoding="utf-8")
    title, meta, toc_lines, body = split_prd(content)
    html = render_page(title, meta, toc_lines, body)
    OUT_PATH.write_text(html, encoding="utf-8")
    print(f"written {OUT_PATH} ({len(html)} bytes)")


if __name__ == "__main__":
    main()
