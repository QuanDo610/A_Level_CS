import glob
import os
import re

WORKSPACE = "/Users/admin/Desktop/ComputerScience"

GFONT_TAG = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">\n'
    '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>\n'
    '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&family=JetBrains+Mono:wght@500;600;700&display=swap" rel="stylesheet">\n'
)

LIGHT_POLISH_CSS = r'''<style data-cs9618-polish="v1">
html, body {
  overflow-x: hidden;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
}
*, *::before, *::after {
  font-family: inherit;
}
code, pre, .code-box, .code-block, .code-content, .mono {
  font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace !important;
}
svg {
  max-width: 100%;
  height: auto;
}
svg text {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
}
ul:not(.toc-list):not(.nav-list), ol {
  padding-left: 22px;
  margin-top: 6px;
  margin-bottom: 10px;
}
li {
  margin-bottom: 4px;
}
.card, .section-card, .callout, .callout-rule, .callout-tip, .callout-warn,
.callout-ms, .callout-trap, .callout-purple, .worked-example, .kc-box,
.case-card, .flashcard, .key-box, .warn-box, .tip-box, .ans-box, .drill-card {
  overflow-wrap: break-word;
  word-wrap: break-word;
  max-width: 100%;
}
pre, .code-box, .code-block, .code-content {
  overflow-x: auto;
  max-width: 100%;
  -webkit-overflow-scrolling: touch;
}
.katex-display {
  overflow-x: auto;
  overflow-y: hidden;
  max-width: 100%;
  padding: 4px 0;
}
.table-scroll {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  margin: 14px 0;
  border-radius: 8px;
}
.table-scroll > table {
  margin: 0 !important;
  min-width: 520px;
}
.toc-list a {
  color: #0369a1 !important;
}
@media (max-width: 720px) {
  body { padding: 14px 10px !important; }
  .card, .section-card { padding: 18px 14px !important; }
}
</style>'''

DARK_POLISH_CSS = r'''<style data-cs9618-polish="v1">
html, body {
  overflow-x: hidden;
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
}
*, *::before, *::after {
  font-family: inherit;
}
code, pre, .code-box, .code-block, .code-content, .mono {
  font-family: 'JetBrains Mono', ui-monospace, SFMono-Regular, Menlo, Monaco, Consolas, monospace !important;
}
svg {
  max-width: 100%;
  height: auto;
}
svg text {
  font-family: 'Inter', -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, Arial, sans-serif;
}
ul:not(.toc-list):not(.nav-list), ol {
  padding-left: 22px;
  margin-top: 6px;
  margin-bottom: 10px;
}
li {
  margin-bottom: 4px;
}
.card, .section-card, .callout, .flashcard {
  overflow-wrap: break-word;
  word-wrap: break-word;
  max-width: 100%;
}
.callout {
  color: #f1f5f9 !important;
}
.callout-title {
  color: #ffffff !important;
}
table.dark-table td {
  color: #e2e8f0;
}
code {
  background: rgba(148, 163, 184, 0.18);
  color: #7dd3fc;
  padding: 2px 6px;
  border-radius: 4px;
}
.flashcard {
  color: #f8fafc;
}
pre, .code-box, .code-block {
  overflow-x: auto;
  max-width: 100%;
  -webkit-overflow-scrolling: touch;
}
.katex-display {
  overflow-x: auto;
  overflow-y: hidden;
  max-width: 100%;
  padding: 4px 0;
}
.table-scroll {
  width: 100%;
  overflow-x: auto;
  -webkit-overflow-scrolling: touch;
  margin: 14px 0;
  border-radius: 8px;
}
.table-scroll > table {
  margin: 0 !important;
  min-width: 520px;
}
@media (max-width: 720px) {
  body { padding: 14px 10px !important; }
  .card { padding: 18px 14px !important; }
}
</style>'''

CLEAN_KATEX_CALL = r"""renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},
        {left: "\\[", right: "\\]", display: true},
        {left: "\\(", right: "\\)", display: false},
        {left: "$", right: "$", display: false}
      ],
      throwOnError: false,
      ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
    })"""

def is_dark_theme(txt: str) -> bool:
    m = re.search(r"--bg\s*:\s*([^;]+);", txt)
    if m and m.group(1).strip().lower() in ("#0b0f19", "#0f172a", "#111827"):
        return True
    return False

def wrap_bare_tables(html: str) -> str:
    """Wrap top-level <table>...</table> outside <script>/<style> unless already inside a scroll wrapper."""
    parts = re.split(r"(<script\b[^>]*>.*?</script>|<style\b[^>]*>.*?</style>)", html, flags=re.S | re.I)
    for i in range(0, len(parts), 2):
        seg = parts[i]
        out = []
        pos = 0
        for m in re.finditer(r"<table\b[^>]*>.*?</table>", seg, flags=re.S | re.I):
            prefix = seg[pos:m.start()]
            tail = seg[max(0, m.start() - 120):m.start()]
            if re.search(r'class="[^"]*(?:table-scroll|table-wrap|table-responsive)[^"]*"[^>]*>\s*$', tail):
                out.append(prefix)
                out.append(m.group(0))
            else:
                out.append(prefix)
                out.append('<div class="table-scroll">\n' + m.group(0) + '\n</div>')
            pos = m.end()
        out.append(seg[pos:])
        parts[i] = "".join(out)
    return "".join(parts)

def normalize_katex_delimiters(html: str) -> str:
    """Ensure renderMathInElement calls include all 4 standard delimiters and throwOnError: false."""
    return re.sub(
        r"renderMathInElement\s*\(\s*document\.body\s*,\s*\{[\s\S]*?\}\s*\)(?=\s*;?\s*(?:\n\s*\}|;|\)))",
        lambda _: CLEAN_KATEX_CALL,
        html,
    )

def polish_file(path: str) -> bool:
    with open(path, "r", encoding="utf-8") as f:
        orig = f.read()
    txt = orig

    # 1. Inject Google Fonts if missing
    if "fonts.googleapis.com" not in txt:
        txt = re.sub(r"(<head\b[^>]*>\s*)", r"\1" + GFONT_TAG, txt, count=1, flags=re.I)

    # 2. Replace or inject polish CSS
    polish_css = DARK_POLISH_CSS if is_dark_theme(txt) else LIGHT_POLISH_CSS
    if 'data-cs9618-polish="v1"' in txt:
        txt = re.sub(r'<style data-cs9618-polish="v1">.*?</style>', lambda _: polish_css, txt, flags=re.S)
    else:
        txt = txt.replace("</head>", polish_css + "\n</head>", 1)

    # 3. Wrap bare tables in .table-scroll
    txt = wrap_bare_tables(txt)

    # 4. Normalize KaTeX delimiters
    if "renderMathInElement" in txt:
        txt = normalize_katex_delimiters(txt)

    if txt != orig:
        with open(path, "w", encoding="utf-8") as f:
            f.write(txt)
        return True
    return False

def main():
    targets = []
    for folder in ("chapter_reviews", "revisions", "practice"):
        targets.extend(sorted(glob.glob(os.path.join(WORKSPACE, folder, "*.html"))))
    changed = 0
    for p in targets:
        if polish_file(p):
            changed += 1
    print(f"Polished {changed}/{len(targets)} HTML files cleanly.")

if __name__ == "__main__":
    main()
