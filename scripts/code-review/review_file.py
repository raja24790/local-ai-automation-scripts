"""Review a code file for bugs, security issues, and improvements.

Usage:
    python scripts/code-review/review_file.py app.py
    python scripts/code-review/review_file.py src/utils.ts
"""
import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from config.settings import chat, load_file, OUTPUT_DIR

SYSTEM = """You are a senior code reviewer. For each issue found, provide:
- **Severity**: CRITICAL / WARNING / INFO
- **Line**: Approximate line number
- **Issue**: What's wrong
- **Fix**: Code example showing the fix

Check for: bugs, security vulnerabilities (OWASP Top 10), performance issues, missing error handling, code style, and test coverage gaps. Be constructive — acknowledge good patterns too."""


def review(file_path: str) -> str:
    code = load_file(file_path)
    filename = Path(file_path).name
    ext = Path(file_path).suffix

    prompt = f"""Review this {ext} file thoroughly:

File: {filename}
```{ext.lstrip('.')}
{code}
```

Provide a structured code review with:
1. **Summary** (1-2 sentences — overall impression)
2. **Critical Issues** (must fix)
3. **Warnings** (should fix)
4. **Suggestions** (nice to have)
5. **What's Good** (positive patterns to keep)"""

    return chat(prompt, system=SYSTEM)


def main():
    parser = argparse.ArgumentParser(description="Review a code file")
    parser.add_argument("file", help="Path to code file")
    args = parser.parse_args()

    print(f"🔍 Reviewing: {args.file}")
    result = review(args.file)

    print("\n" + result)

    out = OUTPUT_DIR / f"review_{Path(args.file).stem}.md"
    out.write_text(f"# Code Review: {args.file}\n\n{result}")
    print(f"\n💾 Saved to: {out}")


if __name__ == "__main__":
    main()
