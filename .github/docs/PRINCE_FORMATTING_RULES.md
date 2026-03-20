# Prince PDF Formatting Rules

Formatting rules for professional document presentation when converting Markdown to PDF via **Markdown Preview Enhanced → Prince**.

These rules apply to all long-form authored documents in this repository (white papers, design documents, reports). They are not style preferences — they are **hard requirements** for print-quality output.

> **v1.4 Update (March 2026):** The CSS template and several rules below were rewritten after the WHITEPAPER.md v1.4 typesetting overhaul exposed critical failures in the original CSS-only approach. See the **Lessons Learned** section at the end for the full post-mortem.

---

## 1. Title Page

- The title page (cover) must stand alone on its own page.
- The title, subtitle, version, author block, and epigraph all share the single title page.
- Decorative elements (emoji, icons, scales graphic) must render correctly in Prince or be removed. If an icon renders as a cut-off glyph or box, replace it with an image or delete it.
- **Learned the hard way:** A single emoji (⚖️) rendered as a broken glyph that consumed an entire page in Prince output. Emoji failures are not cosmetic — they can destroy pagination. Always test emoji in Prince *before* assuming they work.

## 2. Table of Contents

- The "Table of Contents" heading and the TOC list must begin on the **same page**.
- The TOC may flow across multiple pages, but the heading must never appear alone on a page preceding the list.

## 3. Part Headings (h1) and First Sections (h2)

Every Part heading (`# Part X — Title`) must share a page with the **first section heading and its opening content** beneath it. A Part heading must never appear alone on a page.

Specific pairings:

| Part heading | Must share page with |
|---|---|
| Part I — The Case for Change | 1. The Stage Is Set (heading + opening quote) |
| Part II — The Vision | 4. Liquid Democracy Explained (heading + opening paragraph) |
| Part III — How It Works | 7. Self-Sovereign Identity (heading + opening paragraph) |
| Part IV — The Architecture | 13. Technology Stack (heading + table) |
| Part V — The Road Ahead | 16. Phased Delivery (heading + Phase 1) |
| Appendices | Appendix A — Glossary (heading + table start) |

**CSS implication:** Do **not** use `break-before: page` on `h1` or `h2` in global CSS. CSS sibling selectors like `h1 + h2 { break-before: auto; }` are **unreliable** in the Markdown → HTML → Prince pipeline because Markdown generates intervening elements (`<hr>` from `---`, wrapper `<div>`s, `<p>` tags) that break the sibling relationship. The only reliable approach is explicit `<div style="break-before: page;"></div>` wrappers in the document body (see Rule 16).

## 4. Section Headings (h2) and Their Content

Every `h2` section heading must share a page with meaningful content — at minimum its introductory paragraph, opening quote, or first table. A section heading must never appear alone at the bottom of a page.

Prince CSS: `h2 { break-after: avoid; }` handles most cases, but verify that the following content block (paragraph, table, list, blockquote) does not itself force a break that strands the heading.

**Do NOT use `h2 { break-before: page; }` globally.** This was the root cause of every pagination failure in the v1.4 audit — it forced *every* h2 to a new page, stranding Part headings, the TOC title, and the Design Principles heading on pages by themselves. Use explicit `<div style="break-before: page;"></div>` before each h2 that should start a new page (see Rule 16).

## 5. Sub-headings (h3, h4) and Their Content

Sub-headings must always appear on the same page as the content they introduce. A sub-heading at the bottom of a page with its body on the next page is never acceptable.

Specific rules:

- A sub-heading followed by a **numbered or bulleted list** must share the page with the heading, any introductory paragraph, and **at least the first 3 items** of the list. If the list is short enough to fit entirely, keep it together.
- A sub-heading followed by a **table** must share the page with the heading, any introductory paragraph, and the table header row + at least the first 2 data rows.
- A sub-heading followed by a **blockquote** must share the page with the blockquote.

Prince CSS: `h3, h4 { break-after: avoid; }` is necessary but not sufficient. Large tables or lists may still split. Use `break-inside: avoid` on the container or insert `<div style="break-inside: avoid;">` wrappers where needed.

## 6. Tables

- Small tables (≤ 12 rows) should be kept on a single page. Use `break-inside: avoid` on the table.
- Large tables that must span pages should **never orphan fewer than 3 rows** on either side of the break. If only 1–2 rows would appear on a page, force the entire table to the next page.
- The table header row must repeat on continuation pages if Prince supports `thead` display (use `<thead>` in HTML tables).
- A section heading + introductory paragraph + table should fit together when the combined content is ≤ 60% of the page height. If Prince splits them, wrap in a `break-inside: avoid` container or reduce table font size.
- **Converting Markdown tables to HTML tables** with CSS classes (e.g., `class="compact-table"`) gives more reliable font-size control than trying to shrink Markdown tables via CSS selectors. Prince applies HTML table styles more predictably.

## 7. Orphans and Widows

- **Minimum 3 orphan lines.** Never allow fewer than 3 lines of a paragraph at the bottom of a page.
- **Minimum 3 widow lines.** Never allow fewer than 3 lines of a paragraph at the top of a page.
- These apply to all block-level elements: paragraphs, list items, blockquotes, table cells.
- If a section's **last 1–3 lines** bleed onto the next page (orphaned tail), either:
  - Pull the entire final paragraph to the next page, or
  - Tighten the preceding content to reclaim space so everything fits on one page.

Prince CSS:
```css
@page {
  orphans: 3;
  widows: 3;
}
```

## 8. Lists (Ordered and Unordered)

- A list must start on the same page as its introducing heading and paragraph.
- Short lists (≤ 8 items) should be kept intact on a single page using `break-inside: avoid` on the `ul`/`ol`.
- Long lists may span pages, but never orphan fewer than 3 items on either side of the break.
- Nested lists inherit the same rules.

## 9. Code Blocks and Diagrams

- ASCII art diagrams and code blocks (`<pre>`, fenced code blocks) must never split across pages. Use `break-inside: avoid`.
- If a code block is too tall to fit on a single page, it is a sign the block should be shortened or the font size reduced — not that it should be split.

## 10. Blockquotes

- Blockquotes must never split across pages. Use `break-inside: avoid`.
- A blockquote must appear on the same page as the heading or paragraph that introduces it.

## 11. Sections That Should Fit on One Page

When a section (heading + all content) is short enough to fit on a single page, it **must** be kept together. Do not allow Prince to split a half-page section across two pages. Wrap the entire section in a `break-inside: avoid` container if needed.

This applies especially to:
- Design Principles (§6) — heading + 10-row table
- Security & Resilience (§15) — heading + intro + threat table
- Short subsections in §20 (20.4, 20.6, 20.7, 20.8)

## 12. Appendices

- The "Appendices" heading (`# Appendices`) must share a page with the first appendix heading and the start of its content (e.g., Appendix A — Glossary + first rows of glossary table).
- Appendix tables should be sized (font, column width) so that the appendix heading, intro text, and table fit together as compactly as possible. Target: Appendix A (Glossary) on two pages total including heading.
- Appendix B intro paragraph and the first page of the table must be on the same page.
- Appendix C heading must share a page with the references list.

## 13. Version History

- The "Version History" heading and the version table must start on the **same page**.
- If the table wraps to a second page, never orphan a single row. Keep at least 2 rows on each page.

## 14. Document Footer / Closing Block

- The closing block ("LiquidVote / Build the model / Make the old one obsolete" + links + copyright) must appear as a complete unit. Never orphan 1–2 lines of the closing block on a separate page. If it doesn't fit at the bottom of the previous page, move the entire block to a new page.

## 15. Font and Emoji Rendering

- Prince may not render all Unicode emoji correctly. If an emoji renders as a box, missing glyph, or malformed icon (e.g., ⚖️ appearing as a cut-off "P on its side"), **replace it with a PNG/SVG image** or remove it entirely.
- Test all emoji and special characters in Prince output before publishing.

---

## 16. Explicit Page Break Pattern (MANDATORY)

All page breaks must be controlled by **explicit `<div>` wrappers** in the document body — never by CSS `break-before: page` on heading elements.

**Pattern for standalone sections:**
```html
<div style="break-before: page;"></div>

## 17. Funding & Sustainability
```

**Pattern for Part heading + first section (no break between them):**
```html
<div style="break-before: page;"></div>

# Part III — How It Works

## 7. Self-Sovereign Identity
```

**Pattern for keep-together sections:**
```html
<div class="keep-together">

### 20.8 The Sedition Question — Resolved

Content that must stay on one page...

</div>
```

**Why this is mandatory:** CSS sibling selectors (`h1 + h2`, `h1 + hr + h2`) are unreliable in the Markdown → HTML → Prince pipeline. Markdown Preview Enhanced generates `<hr>` elements from `---`, wraps content in `<div>` containers, and inserts elements that break CSS sibling relationships. The v1.4 overhaul proved that no combination of CSS-only selectors can reliably control page breaks in this pipeline. Explicit `<div>` wrappers are the only approach that works 100% of the time.

---

## 17. Utility CSS Classes

The following utility classes should be defined in the `<style>` block and used throughout the document:

| Class | Purpose | CSS |
|---|---|---|
| `.keep-together` | Prevent Prince from splitting a block across pages | `break-inside: avoid` |
| `.page-break` | Force a page break before an element | `break-before: page` |
| `.compact-table` | Shrink a table to fit with its heading on one page | `font-size: 0.9em; padding: 2px 6px` |
| `.security-table` | Smaller table for threat/security content | `font-size: 0.85em; padding: 2px 5px` |
| `.appendix-table` | Compact appendix/glossary tables | `font-size: 0.85em` |
| `.version-table` | Compact version history table | `font-size: 0.82em; padding: 2px 5px` |

**When to convert Markdown tables to HTML:** If a Markdown table + its heading don't fit on one page, convert the table to an HTML `<table>` with the appropriate class and wrap the heading + table in a `<div class="keep-together">`. This gives Prince explicit font-size control that Markdown tables lack.

---

## Prince CSS Template

The following CSS block should appear at the top of any document converted via Prince. This is the **proven working template** from the WHITEPAPER.md v1.4 overhaul:

```html
<style>
/* Prince PDF typesetting — Markdown Preview Enhanced */
@page {
  size: letter;
  margin: 2.5cm 2cm 2.5cm 2cm;
  orphans: 4;
  widows: 4;
}
p {
  orphans: 4;
  widows: 4;
}
/* Title page: generous top margin */
@page:first {
  margin-top: 8cm;
}
/*
 * HEADINGS — NO automatic page breaks.
 * All page breaks are controlled by explicit <div style="break-before: page;">
 * wrappers in the document body. This prevents Prince from stranding
 * Part headings, section headings, or the TOC title on their own pages.
 */
h1, h2 {
  break-before: auto;
  break-after: avoid;   /* keep heading attached to following content */
}
h3, h4 {
  break-after: avoid;
}
/* Never split tables, blockquotes, code blocks, or figures across pages */
table, blockquote, pre, figure {
  break-inside: avoid;
}
/* Keep short lists together */
ul, ol {
  break-inside: avoid;
}
/* Allow TOC list to span pages */
.toc-wrapper ul {
  break-inside: auto;
}
/* Allow long lists to break across pages when wrapped */
.allow-list-break ol {
  break-inside: auto;
}
/* Appendix C — compact to fit on a single page */
.appendix-compact {
  font-size: 0.8em;
}
/* Keep-together utility: wrap any block to prevent Prince splitting it */
.keep-together {
  break-inside: avoid;
}
/* Explicit page-break utility */
.page-break {
  break-before: page;
}
/* Compact table variants — apply to <table>, <td>, and <th> */
.compact-table, .compact-table td, .compact-table th {
  font-size: 0.9em;
  padding: 2px 6px;
}
.security-table, .security-table td, .security-table th {
  font-size: 0.85em;
  padding: 2px 5px;
}
/* Appendix tables — slightly compact; allow page breaks for large tables */
.appendix-table, .appendix-table td, .appendix-table th {
  font-size: 0.9em;
}
.appendix-table table {
  break-inside: auto;
}
.version-table, .version-table td, .version-table th {
  font-size: 0.82em;
  padding: 2px 5px;
}
</style>
```

**CRITICAL:** The `h1, h2 { break-before: auto; }` rule is essential. Do NOT change this to `break-before: page` — that single change caused every pagination failure in the v1.2/v1.3 PDF output. See Lessons Learned below.

---

## Validation Checklist

After every Prince conversion, verify:

- [ ] Title page renders cleanly — no broken emoji, no stray icons
- [ ] TOC heading and list start on the same page
- [ ] Every Part heading shares a page with its first section
- [ ] No heading appears alone at the bottom of any page
- [ ] No section orphans fewer than 3 lines on a page
- [ ] All small tables fit on one page
- [ ] Large tables never orphan fewer than 3 rows
- [ ] All code blocks and ASCII diagrams are intact (not split)
- [ ] Short sections (§6, §15, §20.4, §20.6, §20.7, §20.8) each fit on one page
- [ ] Appendices heading shares a page with Appendix A
- [ ] Version History heading shares a page with the table
- [ ] Closing block ("Build the model...") is not orphaned
- [ ] No broken glyphs or missing characters anywhere in the PDF
- [ ] §20 subsections each start at a clean page break
- [ ] Delegation Rewards section is not orphaned across pages
- [ ] Revised chain counts table (§20.3) stays on one page

---

## Lessons Learned — v1.4 Typesetting Post-Mortem

The following lessons were learned during the March 2026 WHITEPAPER.md v1.4 overhaul. They represent hard-won knowledge from debugging real Prince PDF output.

### Root Cause of All Pagination Failures

The original CSS contained:
```css
h1 { break-before: page; }
h2 { break-before: page; }
```

This single pair of rules caused **every reported problem**:
- TOC heading (`## Table of Contents`) was forced to its own page, separated from the TOC list
- Every Part heading (`# Part X`) was forced to its own page, separated from the first section
- Every section heading was stranded at the top of a page with no content visible until scrolling
- Design Principles (§6) heading appeared alone, separated from its table
- Security & Resilience (§15) heading appeared alone, separated from its threat table

The attempted fix — CSS sibling selectors like `h1 + h2 { break-before: auto; }` — **does not work** because:
1. Markdown `---` (horizontal rules) generate `<hr>` elements between headings
2. Markdown Preview Enhanced wraps content in `<div>` containers
3. The generated HTML structure is `<h1>` → `<hr>` → `<h2>`, not `<h1>` → `<h2>`
4. Even `h1 + hr + h2` is fragile because additional wrapper elements may be inserted

**The fix:** Remove ALL `break-before: page` from heading CSS. Set `h1, h2 { break-before: auto; }`. Control every page break with explicit `<div style="break-before: page;"></div>` wrappers placed in the Markdown source immediately before each section that should start a new page.

### Emoji Rendering Catastrophe

The ⚖️ (scales of justice) emoji was placed in a `<p>` tag on the title page. Prince rendered it as a broken glyph resembling a "P on its side" — and because it was a block element, it consumed an **entire page** by itself. The fix was to remove the emoji entirely. Lesson: never assume emoji will render in Prince; always test, and prefer SVG/PNG for decorative elements.

### Markdown Tables vs. HTML Tables

Markdown tables are convenient but offer no control over font size, padding, or cell formatting in Prince. When a section heading + intro paragraph + table must fit on one page:
1. Convert the Markdown table to an HTML `<table>` with a CSS class (e.g., `class="compact-table"`)
2. Wrap the heading + intro + table in `<div class="keep-together">`
3. Define the class in the `<style>` block with reduced `font-size` and `padding`

This was necessary for: Design Principles (§6), Security & Resilience (§15), Version History, Appendix A, and Appendix B.

### Long Subsection Sequences Need Individual Control

§20 contains 9 subsections (20.1–20.8 plus 20.5.1). Without explicit page breaks, Prince packed them continuously, causing:
- Short subsections split across pages
- Orphaned heading + first 2 lines on one page, body on next
- The final subsection's last line stranded on a new page

Each subsection needed either:
- `<div style="break-before: page;"></div>` before it (for subsections that should start a new page)
- `<div class="keep-together">` wrapper (for short subsections like §20.8 that must not split)

### Apostrophe Encoding Mismatch

When editing the Markdown source, curly/smart apostrophes (`'`, `'`) and straight apostrophes (`'`) are visually identical but different Unicode codepoints. Several multi-replace operations failed because the search string used straight apostrophes while the file contained curly apostrophes (or vice versa). Always copy the exact text from the file when constructing replacement strings.

### keep-together + break-inside: avoid Can Strand Headings

A `<div class="keep-together">` wrapper uses `break-inside: avoid`. If the wrapped content (heading + table/list) is **taller than one page**, Prince cannot honour `break-inside: avoid` — so it places the heading on page N and the overflowing body on page N+1. The heading is stranded alone, which is *worse* than having no wrapper at all.

**Rule:** Only use `keep-together` when the enclosed content **demonstrably fits on one page**. For large tables, use a compact font-size class (e.g., `.security-table` at 0.85em) *inside* the `keep-together` wrapper so the total height stays under one page. If it still overflows, remove the `keep-together` wrapper and rely on `h2 { break-after: avoid; }` + `break-before: page` div — the heading will stay attached to whatever content follows, even if that content breaks across pages.

### Appendix Font Sizing — Measure Twice

When an appendix table bleeds a few orphaned rows onto a third (or second) page, the temptation is to remove font-size constraints completely ("use normal font"). This often makes the overflow *worse* — more content at larger font means more pages, not fewer. The correct approach:

1. **If the goal is fewer pages:** *Decrease* font-size (e.g., 0.85em → 0.9em is still a decrease from 1.0em default). Pick the smallest size that remains legible.
2. **If the goal is filling pages:** *Increase* font-size only when the content currently under-fills its allocated pages (large whitespace at bottom of last page).
3. **Never remove font-size entirely** and assume "normal" will look right — always check the resulting page count in Prince output.

### Numbered Lists Split by Page Breaks

When a long numbered list needs a page break **mid-list** (e.g., placing items 3–4 on a new page because items 1–2 orphan), insert the `<div style="break-before: page;"></div>` between list items. In Markdown, this requires ending the list visually, inserting the div, then restarting the numbering. The `.allow-list-break` wrapper's `ol { break-inside: auto; }` must be active so Prince allows the break.

### Summary of Proven Patterns

| Problem | Solution |
|---|---|
| Heading stranded on its own page | Remove `break-before: page` from CSS; use explicit `<div>` wrapper |
| Part heading separated from first section | Place Part h1 and first h2 after the same `<div style="break-before: page;">` — no `---` between them |
| Table doesn't fit with heading | Convert to HTML table with compact CSS class + `<div class="keep-together">` wrapper |
| Short section split across pages | Wrap in `<div class="keep-together">` |
| Last 1–3 lines orphaned on next page | Wrap section in `<div class="keep-together">` or add page break before it |
| Emoji renders as broken glyph | Remove emoji or replace with SVG/PNG image |
| Markdown table too wide/tall | Convert to HTML `<table>` with font-size class |
| keep-together strandeds heading (content > 1 page) | Shrink content with font-size class, or remove keep-together and rely on `break-after: avoid` |
| Appendix table orphans a few rows | Decrease font-size (e.g., 0.9em) so table fits in fewer pages; don't increase to "normal" |
| Numbered list items orphaned from intro | Use `.allow-list-break` wrapper + `<div style="break-before: page;">` between specific list items |
