#!/usr/bin/env python3
"""Validate WHITEPAPER.pdf pagination against PRINCE_FORMATTING_RULES.md.

Extracts text per page using PyMuPDF and checks:
1. Title page isolation
2. TOC heading + list on same page
3. Part heading + first section pairings
4. No stranded headings (heading alone at bottom of page)
5. Short sections fitting on one page
6. Closing block not orphaned
7. Version History heading + table together
8. Appendices heading + Appendix A together
9. Orphan/widow detection (< 3 lines at page boundaries)
10. §20 subsections getting clean page breaks
11. Delegation Rewards not orphaned
12. No broken emoji/glyphs (checks for common replacement chars)
"""

import re
import sys
import fitz  # PyMuPDF


PDF_PATH = sys.argv[1] if len(sys.argv) > 1 else "WHITEPAPER.pdf"

# ─── helpers ────────────────────────────────────────────────────────────────

def extract_pages(path: str) -> list[dict]:
    """Return list of {num, text, lines} per page."""
    doc = fitz.open(path)
    pages = []
    for i, page in enumerate(doc, 1):
        text = page.get_text("text")
        lines = [l for l in text.split("\n") if l.strip()]
        pages.append({"num": i, "text": text, "lines": lines})
    doc.close()
    return pages


def find_page_containing(pages, pattern, flags=0):
    """Return (page_num, matched_text) for first page matching regex."""
    rx = re.compile(pattern, flags)
    for p in pages:
        m = rx.search(p["text"])
        if m:
            return p["num"], m.group(0)
    return None, None


def find_all_pages_containing(pages, pattern, flags=0):
    """Return list of (page_num, matched_text) for all pages matching regex."""
    rx = re.compile(pattern, flags)
    results = []
    for p in pages:
        m = rx.search(p["text"])
        if m:
            results.append((p["num"], m.group(0)))
    return results


def page_has(pages, page_num, pattern, flags=0):
    """Check if a specific page contains a pattern."""
    if page_num < 1 or page_num > len(pages):
        return False
    return bool(re.search(pattern, pages[page_num - 1]["text"], flags))


def count_content_lines(page):
    """Count non-empty lines on a page."""
    return len(page["lines"])


# ─── checks ─────────────────────────────────────────────────────────────────

PASS = "✓ PASS"
FAIL = "✗ FAIL"
WARN = "⚠ WARN"

results = []


def check(name, passed, detail=""):
    status = PASS if passed else FAIL
    results.append((status, name, detail))
    return passed


def warn(name, detail=""):
    results.append((WARN, name, detail))


# ─── main ───────────────────────────────────────────────────────────────────

pages = extract_pages(PDF_PATH)
total_pages = len(pages)
print(f"PDF: {PDF_PATH}")
print(f"Total pages: {total_pages}")
print()

# 1. Title page
title_pg, _ = find_page_containing(pages, r"LiquidVote", re.IGNORECASE)
if title_pg:
    # Title page should be page 1 and should NOT contain TOC or section content
    has_toc = page_has(pages, 1, r"Table of Contents", re.IGNORECASE)
    has_part = page_has(pages, 1, r"Part\s+[IV]+\s", re.IGNORECASE)
    check("Rule 1: Title page stands alone",
          not has_toc and not has_part,
          f"Page 1 has TOC={has_toc}, Part heading={has_part}")
    # Check for broken emoji/glyphs on title page
    broken = bool(re.search(r'[\ufffd\ufffe\uffff]', pages[0]["text"]))
    check("Rule 1: No broken glyphs on title page", not broken,
          "Found replacement characters" if broken else "")
else:
    check("Rule 1: Title page exists", False, "Could not find 'LiquidVote' on any page")

# 2. TOC heading + list on same page
toc_pg, _ = find_page_containing(pages, r"Table of Contents", re.IGNORECASE)
if toc_pg:
    # Check that the TOC page also has numbered items (section references)
    has_items = page_has(pages, toc_pg, r"\d+\.\s")
    check("Rule 2: TOC heading and list on same page",
          has_items,
          f"TOC heading on page {toc_pg}, has numbered items={has_items}")
else:
    check("Rule 2: TOC exists", False, "No TOC found")

# 3. Part heading + first section pairings
# Skip TOC pages when searching for Part headings in the body
# Determine where TOC ends by finding the last page with bullet TOC entries
toc_end_page = toc_pg if toc_pg else 1
for p in pages:
    if p["num"] > toc_end_page + 4:
        break
    if p["num"] >= toc_pg and re.search(r'^[•◦▪]', p["text"], re.MULTILINE):
        toc_end_page = p["num"]
body_pages = [p for p in pages if p["num"] > toc_end_page]

def find_in_body(pattern, flags=0):
    """Search only body pages (after TOC)."""
    rx = re.compile(pattern, flags)
    for p in body_pages:
        m = rx.search(p["text"])
        if m:
            return p["num"], m.group(0)
    return None, None

part_checks = [
    (r"Part\s+I\b.*Case for Change", r"1\.\s+The Stage", "Part I + §1"),
    (r"Part\s+II\b.*Vision", r"4\.\s+Liquid Democracy", "Part II + §4"),
    (r"Part\s+III\b.*How It Works", r"7\.\s+Self-Sovereign", "Part III + §7"),
    (r"Part\s+IV\b.*Architecture", r"13\.\s+Technology", "Part IV + §13"),
    (r"Part\s+V\b.*Road Ahead", r"16\.\s+Phased", "Part V + §16"),
    (r"Appendices", r"Appendix\s+A", "Appendices + Appendix A"),
]
for part_pat, sect_pat, label in part_checks:
    part_pg, _ = find_in_body(part_pat, re.IGNORECASE)
    if part_pg:
        has_sect = page_has(pages, part_pg, sect_pat, re.IGNORECASE)
        check(f"Rule 3: {label} on same page",
              has_sect,
              f"Part on page {part_pg}, section present={has_sect}")
    else:
        check(f"Rule 3: {label} found", False, "Part heading not found in PDF")

# 4. Section headings not stranded alone
# Check each page: if it has an h2-level heading as the LAST content, that's a problem
section_headings = [
    r"^\d+\.\s+.+",  # numbered sections like "4. Liquid Democracy Explained"
]
for p in pages:
    if not p["lines"]:
        continue
    last_3 = p["lines"][-3:] if len(p["lines"]) >= 3 else p["lines"]
    last_line = p["lines"][-1].strip()
    # Check if last meaningful line is a section heading with nothing after it
    if re.match(r"^\d{1,2}\.\s+[A-Z]", last_line) and len(p["lines"]) > 1:
        # This heading is at the bottom of the page — check if there's content after it
        # (if it's literally the last line, it's stranded)
        heading_lines = [l for l in last_3 if re.match(r"^\d{1,2}\.\s+[A-Z]", l.strip())]
        if heading_lines and last_line in [h.strip() for h in heading_lines]:
            warn(f"Rule 4: Possible stranded heading on page {p['num']}",
                 f"Last line: '{last_line[:60]}...'")

# 5. Short sections that should fit on one page
short_section_checks = [
    (r"6\.\s+Design Principles", "§6 Design Principles"),
    (r"15\.\s+Security", "§15 Security & Resilience"),
    (r"20\.4\s+Team Size", "§20.4 Team Size"),
    (r"20\.6\s+Protocol Selection", "§20.6 Protocol Selection"),
    (r"20\.7\s+Competitor Landscape", "§20.7 Competitor Landscape"),
    (r"20\.8\s+.*Sedition", "§20.8 Sedition Question"),
]
for pat, label in short_section_checks:
    pg, _ = find_page_containing(pages, pat, re.IGNORECASE)
    if pg:
        # For these short sections, all content should ideally be on 1-2 pages
        # Check if the heading page has substantial content (not just the heading)
        line_count = count_content_lines(pages[pg - 1])
        check(f"Rule 11: {label} has content with heading",
              line_count > 5,
              f"Page {pg} has {line_count} content lines")
    else:
        warn(f"Rule 11: {label} not found in PDF")

# 6. Closing block integrity
close_pg, _ = find_page_containing(pages, r"Build the model", re.IGNORECASE)
if close_pg:
    has_copyright = page_has(pages, close_pg, r"copyright|\d{4}", re.IGNORECASE)
    check("Rule 14: Closing block not orphaned",
          has_copyright,
          f"'Build the model' on page {close_pg}, has copyright/year={has_copyright}")
else:
    warn("Rule 14: Closing block not found")

# 7. Version History heading + table
# Use specific pattern to match the heading, not body text mentioning "version history"
vh_pg, _ = find_page_containing(pages, r"^Version History$", re.IGNORECASE | re.MULTILINE)
if not vh_pg:
    # Fallback: find the last page containing "Version History" (it's at the end)
    all_vh = find_all_pages_containing(pages, r"Version History", re.IGNORECASE)
    if all_vh:
        vh_pg = all_vh[-1][0]  # Take the last occurrence
if vh_pg:
    has_version = page_has(pages, vh_pg, r"v?1\.\d", re.IGNORECASE)
    check("Rule 13: Version History heading + table together",
          has_version,
          f"Version History on page {vh_pg}, has version numbers={has_version}")
else:
    warn("Rule 13: Version History not found")

# 8. §20 subsections getting clean breaks
subsection_20 = [
    (r"20\.1\s+.*Gas Cost", "§20.1 Gas Cost"),
    (r"20\.2\s+.*Funding Model", "§20.2 Funding Model"),
    (r"20\.3\s+.*Full.Scale", "§20.3 Full-Scale Cost"),
    (r"20\.4\s+.*Team Size", "§20.4 Team Size"),
    (r"20\.5\s+.*Political Problem", "§20.5 Political Problem"),
    (r"20\.6\s+.*Protocol", "§20.6 Protocol Selection"),
    (r"20\.7\s+.*Competitor", "§20.7 Competitor Landscape"),
    (r"20\.8\s+.*Sedition", "§20.8 Sedition Question"),
]
s20_pages = []
for pat, label in subsection_20:
    pg, matched = find_page_containing(pages, pat, re.IGNORECASE)
    if pg:
        s20_pages.append((pg, label))
    else:
        warn(f"§20 subsection not found: {label}")

# Check each §20 subsection starts near the top of its page (first 8 lines)
for pg, label in s20_pages:
    page_text = pages[pg - 1]["text"]
    lines = pages[pg - 1]["lines"]
    # Find where the subsection heading appears in the page lines
    heading_line_idx = None
    for i, line in enumerate(lines):
        if re.search(label.split(" ", 1)[0].replace("§", ""), line):
            heading_line_idx = i
            break
    if heading_line_idx is not None and heading_line_idx <= 10:
        check(f"§20 break: {label} near top of page {pg}",
              True, f"Heading at line {heading_line_idx} of page")
    elif heading_line_idx is not None:
        warn(f"§20 break: {label} appears at line {heading_line_idx} on page {pg} (may be mid-page)")
    else:
        warn(f"§20 break: Could not locate {label} heading text on page {pg}")

# 9. Delegation Rewards not orphaned
dr_pg, _ = find_page_containing(pages, r"Delegation Rewards.*Incentiviz", re.IGNORECASE)
if dr_pg:
    line_count = count_content_lines(pages[dr_pg - 1])
    check("Delegation Rewards has content with heading",
          line_count > 3,
          f"On page {dr_pg} with {line_count} content lines")
else:
    warn("Delegation Rewards heading not found")

# 10. Check for broken emoji/replacement characters across all pages
broken_pages = []
for p in pages:
    if re.search(r'[\ufffd\ufffe\uffff]', p["text"]):
        broken_pages.append(p["num"])
if broken_pages:
    check("Rule 15: No broken glyphs in document", False,
          f"Replacement characters found on pages: {broken_pages}")
else:
    check("Rule 15: No broken glyphs in document", True, "")

# 11. Basic orphan detection — pages with very few content lines
for p in pages:
    line_count = count_content_lines(p)
    if 0 < line_count <= 2 and p["num"] > 1:
        content = "; ".join(l.strip()[:50] for l in p["lines"][:2])
        warn(f"Possible orphan: Page {p['num']} has only {line_count} lines",
             f"Content: {content}")

# 12. No Backdoors section — check quantum crypto mention
nb_pg, _ = find_page_containing(pages, r"No Backdoors", re.IGNORECASE)
if nb_pg:
    has_falcon = page_has(pages, nb_pg, r"Falcon.512", re.IGNORECASE)
    if not has_falcon:
        # Check next page too
        has_falcon = page_has(pages, nb_pg + 1, r"Falcon.512", re.IGNORECASE)
    check("No Backdoors: Falcon-512 quantum crypto mentioned",
          has_falcon,
          f"No Backdoors starts on page {nb_pg}")
else:
    warn("No Backdoors section not found")

# ─── report ──────────────────────────────────────────────────────────────────

print("=" * 80)
print("VALIDATION REPORT")
print("=" * 80)
print()

passes = sum(1 for s, _, _ in results if s == PASS)
fails = sum(1 for s, _, _ in results if s == FAIL)
warns = sum(1 for s, _, _ in results if s == WARN)

for status, name, detail in results:
    line = f"  {status}  {name}"
    if detail:
        line += f"\n         {detail}"
    print(line)

print()
print(f"Summary: {passes} passed, {fails} failed, {warns} warnings")
print()

# ─── page map ────────────────────────────────────────────────────────────────

print("=" * 80)
print("PAGE MAP — First 2 lines of each page")
print("=" * 80)
for p in pages:
    first_lines = [l.strip() for l in p["lines"][:3]]
    preview = " | ".join(first_lines) if first_lines else "(empty)"
    print(f"  Page {p['num']:3d}: {preview[:100]}")
print()
