---
name: katex-math-formatting
description: >-
  Use this skill whenever authoring or generating HTML, Markdown, or web files containing
  mathematical formulas, scientific notation, LaTeX expressions, or KaTeX rendering.
  Provides strict escaping rules to prevent Python string escape corruption (such as \f -> formfeed,
  \r -> carriage return, \t -> tab, \b -> backspace), exact KaTeX CDN bundle inclusions,
  delimiters configuration, and validation procedures.
---

# KaTeX & Math Formatting Skill Guide

This skill establishes the universal standard for embedding mathematical formulas, equations, and scientific notations using **KaTeX** across all generated HTML reviews, revision dashboards, exams, and Markdown artifacts in Cambridge Computer Science (9618).

---

## 1. KaTeX CDN Standard Header Setup

Every HTML document requiring mathematical formulas must include the official KaTeX CDN stylesheets and JavaScript libraries inside the `<head>` section:

```html
<!-- KaTeX CSS -->
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.css">

<!-- KaTeX Core JS -->
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/katex.min.js"></script>

<!-- KaTeX Auto-Render Extension -->
<script defer src="https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/contrib/auto-render.min.js" onload="renderAllMath()"></script>
```

### Auto-Render Initialization Script

Place this JavaScript function either in `<head>` or before `</body>`:

```javascript
function renderAllMath() {
  if (window.renderMathInElement) {
    renderMathInElement(document.body, {
      delimiters: [
        {left: "$$", right: "$$", display: true},   // Display / Block equations
        {left: "$", right: "$", display: false},     // Inline formulas
        {left: "\\[", right: "\\]", display: true},  // LaTeX display delimiters
        {left: "\\(", right: "\\)", display: false}  // LaTeX inline delimiters
      ],
      throwOnError: false,
      ignoredTags: ["script", "noscript", "style", "textarea", "pre", "code"]
    });
  }
}
```

---

## 2. Preventing Python String Escape Corruption (CRITICAL)

When creating HTML files via Python scripts or heredocs (`python3 -c "..."` or multi-line strings), Python interprets certain backslashes as ASCII control characters **BEFORE** writing to disk:

| LaTeX Command | Python Misinterpretation | Corrupted Output in HTML | Fix / Rule |
| :--- | :--- | :--- | :--- |
| `\frac{a}{b}` | `\f` becomes ASCII Form Feed (`\x0c`) | `rac{a}{b}` (Broken syntax!) | Use raw string `r"\frac{a}{b}"` or double escape `\\frac{a}{b}` |
| `\right)` | `\r` becomes Carriage Return (`\r`) | `ight)` (Missing `\right`!) | Use `r"\right)"` or `\\right)` |
| `\text{...}` | `\t` becomes Tab (`\t` = `\x09`) | `<TAB>ext{...}` (Broken!) | Use `r"\text{...}"` or `\\text{...}` |
| `\begin{...}` | `\b` becomes Backspace (`\x08`) | `<BS>egin{...}` (Broken!) | Use `r"\begin{...}"` or `\\begin{...}` |
| `\times` | `\t` becomes Tab | `<TAB>imes` | Use `r"\times"` or `\\times` |
| `\theta` | `\t` becomes Tab | `<TAB>heta` | Use `r"\theta"` or `\\theta` |
| `\sigma` | `\s` produces SyntaxWarning | `\sigma` | Use `r"\sigma"` or `\\sigma` |

### The Golden Rules for File Generation

1. **Always use Raw Strings (`r"""..."""`)** for any multi-line Python template containing LaTeX math.
2. In bash heredocs (`cat << 'EOF' > file.py`), **always quote `'EOF'`** so bash does not interpret backslashes prior to passing to Python.
3. If constructing strings dynamically with `format()` or f-strings, double all backslashes: `\\\\frac`, `\\\\right`, `\\\\text`.
4. Never mix Markdown syntax like `**bold**` inside inline LaTeX `$f$`. Use HTML tags `<strong>...</strong>` outside, or `\mathbf{...}` inside KaTeX.

---

## 3. Standard Formula Templates for Cambridge 9618

### Multi-Layer Perceptrons & Neural Networks (Chapter 22)

```html
<!-- Neuron Activation -->
$$y_j = f\left(\sum_{i} w_{ij} x_i + b_j\right)$$

<!-- Sigmoid Activation Function -->
$$\sigma(z) = \frac{1}{1 + e^{-z}}$$

<!-- ReLU Activation Function -->
$$\text{ReLU}(z) = \max(0, z)$$

<!-- Backpropagation Error Delta -->
$$\text{Error} = \text{Target} - \text{Actual Output}$$
```

### Graph Search & A* Evaluation (Chapter 22)

```html
<!-- A* Cost Evaluation -->
$$f(n) = g(n) + h(n)$$

<!-- Heuristic Admissibility Condition -->
$$h(n) \le h^*(n)$$
```

### Big O Notation & Logarithmic Bounds (Chapter 23)

```html
<!-- Hierarchy of Time Complexities -->
$$O(1) < O(\log n) < O(n) < O(n \log n) < O(n^2) < O(2^n)$$

<!-- Binary Tree Height & Logarithm -->
$$\text{Height} = \lceil\log_2(n + 1)\rceil$$
```

---

## 4. Post-Generation Verification Checklist

After generating any file containing LaTeX or KaTeX math, run this one-line verification script:

```bash
python3 -c "
import re
with open('<path_to_html>', 'r', encoding='utf-8') as f:
    text = f.read()

corruptions = []
if '\x0c' in text: corruptions.append('Form-feed (broken \\frac)')
if '\x08' in text: corruptions.append('Backspace (broken \\begin)')
if '\t' in text and re.search(r'\text\{', text): corruptions.append('Tab-eaten \\text')
if re.search(r'[\w_\s]ight\)', text):
    m = re.findall(r'.{0,10}ight\).{0,10}', text)
    bad = [x for x in m if not any(w in x.lower() for w in ['light)', 'weight)', 'height)', 'right)', 'eight)', 'sight)', 'tight)', 'night)', 'bright)'])]
    if bad: corruptions.append(f'Broken \\right: {bad}')

if corruptions:
    print('FAILED:', corruptions)
else:
    print('PASSED: All LaTeX formulas are cleanly escaped.')
"
```
