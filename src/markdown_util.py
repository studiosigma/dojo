"""Zero-dependency Markdown + YAML frontmatter parser for DOJO Insight articles."""

import html
import re
from pathlib import Path


def parse_frontmatter(raw: str) -> tuple[dict[str, str], str]:
    """Parse simple key: value YAML frontmatter from a Markdown file."""
    text = raw.lstrip("\ufeff")
    if not text.startswith("---"):
        return {}, text

    parts = text.split("---", 2)
    if len(parts) < 3:
        return {}, text

    meta_block = parts[1].strip()
    body = parts[2].strip()
    meta: dict[str, str] = {}

    for line in meta_block.splitlines():
        line = line.strip()
        if not line or line.startswith("#") or ":" not in line:
            continue
        key, val = line.split(":", 1)
        key = key.strip()
        val = val.strip()
        if (val.startswith('"') and val.endswith('"')) or (val.startswith("'") and val.endswith("'")):
            val = val[1:-1]
        meta[key] = val

    return meta, body


def _inline_md(text: str) -> str:
    """Convert inline Markdown (**bold**, *italic*, `code`, [text](url), ![alt](src)) to HTML."""
    code_tokens: list[str] = []

    def _stash_code(m: re.Match) -> str:
        idx = len(code_tokens)
        code_tokens.append(f"<code>{html.escape(m.group(1))}</code>")
        return f"\x00CODE{idx}\x00"

    text = re.sub(r"`([^`]+)`", _stash_code, text)
    text = html.escape(text, quote=False)

    # Images before links
    text = re.sub(
        r"!\[([^\]]*)\]\(([^)\s]+)\)",
        lambda m: f'<img src="{html.escape(m.group(2), quote=True)}" alt="{html.escape(m.group(1), quote=True)}" loading="lazy">',
        text,
    )
    # Links
    text = re.sub(
        r"\[([^\]]+)\]\(([^)\s]+)\)",
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}">{m.group(1)}</a>',
        text,
    )
    # Bold then italic
    text = re.sub(r"\*\*([^*]+)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)

    for idx, token in enumerate(code_tokens):
        text = text.replace(f"\x00CODE{idx}\x00", token)
    return text


def markdown_to_html(md: str) -> str:
    """Convert standard Markdown blocks into clean semantic HTML."""
    lines = md.splitlines()
    out: list[str] = []
    i = 0
    n = len(lines)

    while i < n:
        line = lines[i]
        stripped = line.strip()

        if not stripped:
            i += 1
            continue

        # Fenced code block
        if stripped.startswith("```"):
            code_lines: list[str] = []
            i += 1
            while i < n and not lines[i].strip().startswith("```"):
                code_lines.append(html.escape(lines[i]))
                i += 1
            i += 1
            out.append(f"<pre><code>{chr(10).join(code_lines)}</code></pre>")
            continue

        # Headings (##, ###, ####)
        heading_match = re.match(r"^(#{2,4})\s+(.+)$", stripped)
        if heading_match:
            level = len(heading_match.group(1))
            out.append(f"<h{level}>{_inline_md(heading_match.group(2).strip())}</h{level}>")
            i += 1
            continue

        # Blockquote
        if stripped.startswith(">"):
            quote_lines: list[str] = []
            while i < n and lines[i].strip().startswith(">"):
                quote_lines.append(_inline_md(lines[i].strip().lstrip(">").strip()))
                i += 1
            out.append(f"<blockquote><p>{' '.join(quote_lines)}</p></blockquote>")
            continue

        # Standalone image line
        if re.match(r"^!\[[^\]]*\]\([^)\s]+\)$", stripped):
            out.append(f"<p>{_inline_md(stripped)}</p>")
            i += 1
            continue

        # Unordered list (supports loose blank lines between items)
        if re.match(r"^[-*]\s+", stripped):
            items: list[str] = []
            while i < n:
                cur = lines[i].strip()
                if re.match(r"^[-*]\s+", cur):
                    item_text = re.sub(r"^[-*]\s+", "", cur, count=1)
                    items.append(f"  <li>{_inline_md(item_text)}</li>")
                    i += 1
                elif not cur and i + 1 < n and re.match(r"^[-*]\s+", lines[i + 1].strip()):
                    i += 1
                else:
                    break
            out.append("<ul>\n" + "\n".join(items) + "\n</ul>")
            continue

        # Ordered list (supports loose blank lines between items)
        if re.match(r"^\d+\.\s+", stripped):
            items = []
            while i < n:
                cur = lines[i].strip()
                if re.match(r"^\d+\.\s+", cur):
                    item_text = re.sub(r"^\d+\.\s+", "", cur, count=1)
                    items.append(f"  <li>{_inline_md(item_text)}</li>")
                    i += 1
                elif not cur and i + 1 < n and re.match(r"^\d+\.\s+", lines[i + 1].strip()):
                    i += 1
                else:
                    break
            out.append("<ol>\n" + "\n".join(items) + "\n</ol>")
            continue

        # Paragraph
        para_lines: list[str] = []
        while i < n:
            cur = lines[i].strip()
            if (
                not cur
                or cur.startswith("#")
                or cur.startswith(">")
                or cur.startswith("```")
                or re.match(r"^[-*]\s+", cur)
                or re.match(r"^\d+\.\s+", cur)
            ):
                break
            para_lines.append(cur)
            i += 1
        out.append(f"<p>{_inline_md(' '.join(para_lines))}</p>")

    return "\n\n".join(out)


def load_markdown_articles(content_dir: Path) -> list[dict]:
    """Load and parse all Markdown articles from content/insight/*.md."""
    articles: list[dict] = []
    if not content_dir.exists():
        return articles

    for md_file in sorted(content_dir.glob("*.md")):
        meta, body = parse_frontmatter(md_file.read_text(encoding="utf-8"))
        slug = meta.get("slug") or md_file.stem
        words = len(body.split())
        default_read = f"{max(2, round(words / 180))} menit baca"
        articles.append(
            {
                "slug": slug,
                "title": meta.get("title", slug.replace("-", " ").title()),
                "category": meta.get("category", "Website"),
                "read_time": meta.get("read_time") or default_read,
                "date": str(meta.get("date", "2026-12-01"))[:10],
                "meta_desc": meta.get("meta_desc", ""),
                "excerpt": meta.get("excerpt", ""),
                "content": markdown_to_html(body),
            }
        )

    articles.sort(key=lambda a: a["date"], reverse=True)
    return articles
