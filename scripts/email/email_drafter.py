"""Draft professional emails from bullet points.

Usage:
    python scripts/email/email_drafter.py --to "client" --tone professional --points "project delayed 2 weeks" "need additional budget" "proposing new timeline"
    python scripts/email/email_drafter.py --to "team" --tone casual --points "sprint review friday" "bring demos"
"""
import sys
import argparse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent.parent))
from config.settings import chat, OUTPUT_DIR

SYSTEM = """You are a professional email writer. Write clear, concise emails that get results. Always include a subject line. Match the requested tone exactly."""


def draft_email(to: str, points: list, tone: str = "professional") -> str:
    bullet_points = "\n".join(f"- {p}" for p in points)

    prompt = f"""Write an email with these details:

To: {to}
Tone: {tone}
Key points to cover:
{bullet_points}

Provide:
1. Subject line (under 50 characters)
2. Email body
3. Appropriate sign-off

Keep it concise — under 200 words for the body."""

    return chat(prompt, system=SYSTEM)


def main():
    parser = argparse.ArgumentParser(description="Draft an email from bullet points")
    parser.add_argument("--to", required=True, help="Recipient description (e.g., 'client', 'manager')")
    parser.add_argument("--tone", default="professional", choices=["professional", "casual", "formal", "friendly", "urgent"])
    parser.add_argument("--points", nargs="+", required=True, help="Key points to cover")
    args = parser.parse_args()

    print(f"✉️ Drafting email to: {args.to} (tone: {args.tone})")
    result = draft_email(args.to, args.points, args.tone)

    print("\n" + result)

    out = OUTPUT_DIR / "email_draft.md"
    out.write_text(result)
    print(f"\n💾 Saved to: {out}")


if __name__ == "__main__":
    main()
