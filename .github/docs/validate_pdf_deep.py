#!/usr/bin/env python3
"""Deep-dive analysis of WHITEPAPER.pdf — detailed page-by-page audit."""

import re
import sys
import fitz

PDF_PATH = sys.argv[1] if len(sys.argv) > 1 else "WHITEPAPER.pdf"
doc = fitz.open(PDF_PATH)
pages = []
for i, page in enumerate(doc, 1):
    text = page.get_text("text")
    lines = [l for l in text.split("\n") if l.strip()]
    pages.append({"num": i, "text": text, "lines": lines})
doc.close()

# ── 1. Find the REAL body locations (skip TOC pages 2-3) ──
print("=" * 80)
print("BODY SECTION LOCATIONS (skipping TOC on pages 2-3)")
print("=" * 80)

body_patterns = [
    ("Part I", r"Part\s+I\b.*Case for Change"),
    ("§1", r"^1\.\s+The Stage", re.MULTILINE),
    ("Part II", r"Part\s+II\b.*Vision"),
    ("§4", r"^4\.\s+Liquid Democracy", re.MULTILINE),
    ("Part III", r"Part\s+III\b.*How It Works"),
    ("§7", r"^7\.\s+Self-Sovereign", re.MULTILINE),
    ("Part IV", r"Part\s+IV\b.*Architecture"),
    ("§13", r"^13\.\s+Technology", re.MULTILINE),
    ("Part V", r"Part\s+V\b.*Road Ahead"),
    ("§16", r"^16\.\s+Phased", re.MULTILINE),
    ("Appendices", r"^Appendices$"),
    ("Appendix A", r"Appendix\s+A\s.*Glossary"),
    ("Version History", r"^Version History$"),
    ("§6 Design Principles", r"^6\.\s+Design Principles", re.MULTILINE),
    ("§15 Security", r"^15\.\s+Security", re.MULTILINE),
    ("§17 Funding", r"^17\.\s+Funding", re.MULTILINE),
    ("§18 Legal", r"^18\.\s+Legal", re.MULTILINE),
    ("§20 Known Weaknesses", r"^20\.\s+Known Weaknesses", re.MULTILINE),
    ("§21 Call to Action", r"^21\.\s+Call to Action", re.MULTILINE),
]

for label, pat, *flags in body_patterns:
    f = flags[0] if flags else 0
    for p in pages:
        if p["num"] <= 3:  # skip TOC (pages 2-3)
            continue
        if re.search(pat, p["text"], f):
            # Find which line
            for i, line in enumerate(p["lines"]):
                if re.search(pat.lstrip("^"), line, f):
                    print(f"  {label:25s} → page {p['num']:3d}, line {i} of {len(p['lines'])}")
                    break
            else:
                print(f"  {label:25s} → page {p['num']:3d} (text match but not in lines)")
            break
    else:
        print(f"  {label:25s} → NOT FOUND in body")

# ── 2. Part + first section PAIRINGS (body only) ──
print()
print("=" * 80)
print("PART + FIRST SECTION PAIRINGS (must be on same page)")
print("=" * 80)

pairings = [
    ("Part I", r"Part\s+I\b", r"1\.\s+The Stage", "§1"),
    ("Part II", r"Part\s+II\b", r"4\.\s+Liquid Democracy", "§4"),
    ("Part III", r"Part\s+III\b", r"7\.\s+Self-Sovereign", "§7"),
    ("Part IV", r"Part\s+IV\b", r"13\.\s+Technology", "§13"),
    ("Part V", r"Part\s+V\b", r"16\.\s+Phased", "§16"),
    ("Appendices", r"^Appendices$", r"Appendix\s+A", "Appendix A"),
]

for label, part_pat, sect_pat, sect_label in pairings:
    part_pg = None
    for p in pages:
        if p["num"] <= 3:  # skip TOC
            continue
        if re.search(part_pat, p["text"]):
            part_pg = p["num"]
            break
    if part_pg:
        has_sect = bool(re.search(sect_pat, pages[part_pg - 1]["text"]))
        status = "✓ SAME PAGE" if has_sect else "✗ DIFFERENT PAGES"
        print(f"  {status}  {label} (pg {part_pg}) + {sect_label}")
    else:
        print(f"  ✗ NOT FOUND  {label}")

# ── 3. Check for dollar-sign math corruption ──
print()
print("=" * 80)
print("DOLLAR SIGN / MATH CORRUPTION CHECK")
print("=" * 80)

for p in pages:
    # Look for telltale signs: words smashed together with no spaces, or
    # patterns like "numberK/yearsometext"
    if re.search(r'\d+K/year[a-z]', p["text"], re.IGNORECASE):
        excerpt = re.findall(r'.{0,40}\d+K/year[a-z].{0,40}', p["text"], re.IGNORECASE)
        for e in excerpt[:3]:
            print(f"  ✗ Page {p['num']}: MATH CORRUPTION: ...{e.strip()[:80]}...")
    # Also check for missing spaces around dollar amounts
    if re.search(r'[a-z]\$\d|[a-z]~\$\d', p["text"]):
        excerpt = re.findall(r'.{0,20}[a-z]~?\$\d.{0,20}', p["text"])
        for e in excerpt[:2]:
            print(f"  ⚠ Page {p['num']}: Possible $ issue: ...{e.strip()[:60]}...")

# ── 4. Orphan / thin page analysis ──
print()
print("=" * 80)
print("THIN PAGES (≤ 5 content lines) — potential orphans")
print("=" * 80)

for p in pages:
    n = len(p["lines"])
    if n == 0:
        print(f"  Page {p['num']:3d}: EMPTY PAGE")
    elif n <= 5:
        content = " | ".join(l.strip()[:50] for l in p["lines"])
        print(f"  Page {p['num']:3d}: {n} lines — {content[:100]}")

# ── 5. TOC analysis ──
print()
print("=" * 80)
print("TOC ANALYSIS")
print("=" * 80)
for pg_num in [3, 4, 5]:
    p = pages[pg_num - 1]
    print(f"  Page {pg_num} ({len(p['lines'])} lines):")
    for line in p["lines"][:10]:
        print(f"    {line.strip()[:80]}")
    if len(p["lines"]) > 10:
        print(f"    ... ({len(p['lines']) - 10} more lines)")

# ── 6. Check for checkmark rendering issues ──
print()
print("=" * 80)
print("CHECKBOX/CHECKMARK RENDERING")
print("=" * 80)
for p in pages:
    if "⯑" in p["text"] or "✅" in p["text"] or "☐" in p["text"]:
        matches = re.findall(r'.{0,10}[⯑✅☐].{0,30}', p["text"])
        for m in matches[:3]:
            print(f"  Page {p['num']}: {m.strip()[:60]}")

# ── 7. Full content of problem pages ──
print()
print("=" * 80)
print("FULL CONTENT OF PROBLEM PAGES")
print("=" * 80)

for pg_num in [2, 3, 19, 32, 64, 77, 78]:
    if pg_num <= len(pages):
        p = pages[pg_num - 1]
        print(f"\n--- Page {pg_num} ({len(p['lines'])} lines) ---")
        for line in p["lines"][:20]:
            print(f"  {line.strip()[:100]}")
        if len(p["lines"]) > 20:
            print(f"  ... ({len(p['lines']) - 20} more lines)")
