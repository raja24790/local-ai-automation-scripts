"""Summarize all documents in a folder. Outputs a combined report.

Usage:
    python scripts/research/batch_summarize.py ./my-documents/
    python scripts/research/batch_summarize.py ./papers/ --level tldr
"""
import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from config.settings import chat, load_file, OUTPUT_DIR

SUPPORTED = {".pdf", ".docx", ".txt", ".md"}


def batch_summarize(dir_path: str, level: str = "executive") -> str:
    path = Path(dir_path)
    files = sorted(f for f in path.rglob("*") if f.suffix.lower() in SUPPORTED)

    if not files:
        return f"No supported files found in {dir_path}"

    print(f"Found {len(files)} documents\n")
    summaries = []

    for i, file in enumerate(files, 1):
        print(f"  [{i}/{len(files)}] Summarizing: {file.name}...", end=" ", flush=True)
        try:
            text = load_file(str(file))
            if len(text) > 30000:
                text = text[:30000]

            if level == "tldr":
                prompt = f"Summarize in 1-2 sentences:\n\n{text}"
            else:
                prompt = f"Write a 3-5 sentence executive summary:\n\n{text}"

            summary = chat(prompt)
            summaries.append(f"## {file.name}\n\n{summary}")
            print("✅")
        except Exception as e:
            summaries.append(f"## {file.name}\n\n❌ Error: {str(e)}")
            print(f"❌ {e}")

    return "\n\n---\n\n".join(summaries)


def main():
    parser = argparse.ArgumentParser(description="Summarize all documents in a folder")
    parser.add_argument("directory", help="Path to folder with documents")
    parser.add_argument("--level", choices=["tldr", "executive"], default="executive")
    args = parser.parse_args()

    print(f"📁 Batch summarizing: {args.directory}")
    result = batch_summarize(args.directory, args.level)

    out = OUTPUT_DIR / "batch_summary.md"
    out.write_text(f"# Batch Summary Report\n\nSource: {args.directory}\n\n{result}")
    print(f"\n💾 Report saved to: {out}")


if __name__ == "__main__":
    main()
