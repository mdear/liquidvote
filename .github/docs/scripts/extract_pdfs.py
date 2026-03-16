#!/usr/bin/env python3
"""Extract text from all PDF files in the Discord export."""
import os
import sys
from pathlib import Path

try:
    from PyPDF2 import PdfReader
except ImportError:
    print("PyPDF2 not installed. Run: pip3 install PyPDF2")
    sys.exit(1)

EXPORT_ROOT = "/mnt/c/DiscordExport/CanaDAO\U0001f1e8\U0001f1e6"
OUTPUT_DIR = "/home/mdear/workspaces/git/liquidvote/.github/docs/raw_extracts/pdfs"

def extract_pdf(pdf_path, output_path):
    """Extract text from a PDF file."""
    try:
        reader = PdfReader(pdf_path)
        text = ""
        for i, page in enumerate(reader.pages):
            page_text = page.extract_text()
            if page_text:
                text += f"\n--- Page {i+1} ---\n{page_text}"
        
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"Source PDF: {pdf_path}\n")
            f.write(f"Pages: {len(reader.pages)}\n")
            f.write("=" * 80 + "\n")
            f.write(text)
        
        return len(reader.pages), len(text)
    except Exception as e:
        print(f"  ERROR: {e}", file=sys.stderr)
        with open(output_path, 'w', encoding='utf-8') as f:
            f.write(f"Source PDF: {pdf_path}\n")
            f.write(f"ERROR: Could not extract text: {e}\n")
        return 0, 0

def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    pdf_files = sorted(Path(EXPORT_ROOT).rglob('*.pdf'))
    print(f"Found {len(pdf_files)} PDF files")
    
    for pdf_path in pdf_files:
        # Create safe filename
        rel_path = str(pdf_path.relative_to(EXPORT_ROOT))
        safe_name = rel_path.replace('/', '__').replace('\\', '__')
        safe_name = ''.join(c for c in safe_name if c.isascii() or c in '-_. ')
        safe_name = safe_name.strip().replace(' ', '_')
        safe_name = safe_name.replace('.pdf', '.txt')
        
        output_path = os.path.join(OUTPUT_DIR, safe_name)
        pages, chars = extract_pdf(str(pdf_path), output_path)
        print(f"  {pdf_path.name}: {pages} pages, {chars} chars -> {output_path}")
    
    print(f"\nDone! Extracted {len(pdf_files)} PDFs to {OUTPUT_DIR}")

if __name__ == '__main__':
    main()
