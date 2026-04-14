"""Extract named entities (people, dates, amounts, orgs) from documents.

Usage:
    python scripts/extraction/extract_entities.py contract.pdf
    python scripts/extraction/extract_entities.py meeting_notes.txt
"""
import sys
import json
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from config.settings import chat, load_file, OUTPUT_DIR

SYSTEM = """You are a precise information extractor. Extract named entities from text and return them as structured JSON. Be thorough but only extract entities that are clearly stated — never infer or guess."""


def extract(file_path: str) -> str:
    text = load_file(file_path)
    if len(text) > 30000:
        text = text[:30000]

    prompt = f"""Extract all named entities from this document and return as JSON:

```
{text}
```

Return this exact JSON structure:
{{
  "people": [{{"name": "...", "role": "...", "context": "..."}}],
  "organizations": [{{"name": "...", "type": "company/agency/etc", "context": "..."}}],
  "dates": [{{"date": "...", "event": "..."}}],
  "amounts": [{{"value": "...", "currency": "...", "context": "..."}}],
  "locations": [{{"name": "...", "type": "city/country/address"}}],
  "key_terms": [{{"term": "...", "definition_or_context": "..."}}]
}}

Only include categories that have actual entities found. Be precise with quotes and formatting."""

    return chat(prompt, system=SYSTEM)


def main():
    parser = argparse.ArgumentParser(description="Extract entities from a document")
    parser.add_argument("file", help="Path to document")
    args = parser.parse_args()

    print(f"🔎 Extracting entities from: {args.file}")
    result = extract(args.file)

    print("\n" + result)

    out = OUTPUT_DIR / f"entities_{Path(args.file).stem}.json"
    out.write_text(result)
    print(f"\n💾 Saved to: {out}")


if __name__ == "__main__":
    main()
