"""Local AI Automation Scripts — Configuration"""
import os
from pathlib import Path
from dotenv import load_dotenv

load_dotenv()

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
OLLAMA_MODEL = os.getenv("OLLAMA_MODEL", "llama3.1")
OUTPUT_DIR = Path(os.getenv("OUTPUT_DIR", "./output"))
OUTPUT_DIR.mkdir(exist_ok=True)


def chat(prompt: str, system: str = "", model: str = OLLAMA_MODEL) -> str:
    """Send a chat request to Ollama and return the response text."""
    import requests
    messages = []
    if system:
        messages.append({"role": "system", "content": system})
    messages.append({"role": "user", "content": prompt})

    response = requests.post(
        f"{OLLAMA_BASE_URL}/api/chat",
        json={"model": model, "messages": messages, "stream": False},
        timeout=120,
    )
    response.raise_for_status()
    return response.json()["message"]["content"]


def load_file(path: str) -> str:
    """Load text from PDF, DOCX, TXT, or MD file."""
    p = Path(path)
    ext = p.suffix.lower()

    if ext == ".pdf":
        import fitz
        doc = fitz.open(str(p))
        text = "\n\n".join(page.get_text() for page in doc)
        doc.close()
        return text
    elif ext == ".docx":
        import docx
        doc = docx.Document(str(p))
        return "\n\n".join(p.text for p in doc.paragraphs if p.text.strip())
    elif ext in (".txt", ".md", ".csv", ".py", ".js", ".ts", ".json"):
        return p.read_text(encoding="utf-8", errors="replace")
    else:
        return p.read_text(encoding="utf-8", errors="replace")
