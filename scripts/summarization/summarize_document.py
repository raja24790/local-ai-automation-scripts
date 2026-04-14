"""Summarize any document (PDF, DOCX, TXT) at 3 detail levels.

Usage:
    python scripts/summarization/summarize_document.py report.pdf
    python scripts/summarization/summarize_document.py report.pdf --level detailed
"""
import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from config.settings import chat, load_file, OUTPUT_DIR

SYSTEM = """You are an expert summarizer. Provide clear, accurate summaries that preserve key information."""


def summarize(file_path: str, level: str = "all") -> str:
    text = load_file(file_path)
    filename = Path(file_path).name

    if len(text) > 50000:
        text = text[:50000] + "\n\n[...truncated at 50,000 characters]"

    if level == "all":
        prompt = f"""Summarize this document at three levels:

**TL;DR** (1-2 sentences): The single most important takeaway.

**Executive Summary** (3-5 sentences): Key points a decision-maker needs.

**Detailed Summary** (2-4 paragraphs): Main arguments, evidence, and conclusions. Preserve specific numbers, names, and dates.

Document ({filename}):
{text}"""
    elif level == "tldr":
        prompt = f"Summarize in 1-2 sentences:\n\n{text}"
    elif level == "executive":
        prompt = f"Write a 3-5 sentence executive summary:\n\n{text}"
    elif level == "detailed":
        prompt = f"Write a detailed summary (2-4 paragraphs) preserving key data:\n\n{text}"
    else:
        prompt = f"Summarize:\n\n{text}"

    return chat(prompt, system=SYSTEM)


def main():
    parser = argparse.ArgumentParser(description="Summarize a document")
    parser.add_argument("file", help="Path to PDF, DOCX, or TXT file")
    parser.add_argument("--level", choices=["all", "tldr", "executive", "detailed"], default="all")
    args = parser.parse_args()

    print(f"📄 Summarizing: {args.file}")
    result = summarize(args.file, args.level)

    print("\n" + result)

    out = OUTPUT_DIR / f"summary_{Path(args.file).stem}.md"
    out.write_text(f"# Summary: {args.file}\n\n{result}")
    print(f"\n💾 Saved to: {out}")


if __name__ == "__main__":
    main()
