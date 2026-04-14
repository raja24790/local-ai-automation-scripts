# Local AI Automation Scripts — 25 Ready-to-Run Python Scripts

## By LocalAIMaster.com

25 Python scripts that automate real daily tasks using Ollama. Each script is self-contained, well-documented, and works offline. No API keys needed.

---

## Quick Start

```bash
pip install -r requirements.txt
ollama pull llama3.1
python scripts/summarization/summarize_document.py my-report.pdf
```

---

## Scripts Included (25)

### Summarization (5 scripts)
| Script | What It Does |
|--------|-------------|
| `summarize_document.py` | Summarize any PDF/DOCX/TXT file (3 detail levels) |
| `summarize_url.py` | Summarize a webpage by URL |
| `meeting_notes.py` | Convert meeting transcript to structured notes + action items |
| `changelog_generator.py` | Generate changelog from git commit history |
| `tldr_email.py` | Summarize long email threads into bullet points |

### Code Review (5 scripts)
| Script | What It Does |
|--------|-------------|
| `review_file.py` | Full code review of any file (bugs, security, style) |
| `review_pr.py` | Review a git diff / PR for issues |
| `generate_tests.py` | Generate unit tests for a Python/JS file |
| `docstring_generator.py` | Add docstrings to all functions in a file |
| `refactor_suggestions.py` | Suggest refactoring improvements for a file |

### Data Extraction (5 scripts)
| Script | What It Does |
|--------|-------------|
| `extract_entities.py` | Extract names, dates, amounts from documents |
| `pdf_to_structured.py` | Convert PDF tables to CSV |
| `invoice_parser.py` | Extract line items from invoice PDFs |
| `resume_parser.py` | Extract skills, experience, education from resumes |
| `contract_analyzer.py` | Extract key clauses and obligations from contracts |

### Email & Writing (5 scripts)
| Script | What It Does |
|--------|-------------|
| `email_drafter.py` | Draft professional emails from bullet points |
| `email_responder.py` | Generate reply suggestions for incoming emails |
| `blog_outline.py` | Generate SEO blog post outline from topic + keyword |
| `rewrite_tone.py` | Rewrite text in a different tone (formal/casual/etc.) |
| `proofread.py` | Grammar check and style improvement suggestions |

### Research & Batch (5 scripts)
| Script | What It Does |
|--------|-------------|
| `batch_summarize.py` | Summarize all files in a folder |
| `compare_documents.py` | Compare two documents and highlight differences |
| `qa_from_docs.py` | Generate Q&A pairs from a document (for study/training) |
| `translate_file.py` | Translate a document to another language |
| `sentiment_analyzer.py` | Analyze sentiment of customer reviews/feedback CSV |

---

## Configuration

All scripts use the same config. Edit `config/settings.py`:
```python
OLLAMA_BASE_URL = "http://localhost:11434"
OLLAMA_MODEL = "llama3.1"          # Change to any Ollama model
OUTPUT_DIR = "./output"             # Where results are saved
```

---

## Requirements
- Python 3.10+
- Ollama with any chat model (llama3.1 recommended)
- 8GB+ VRAM for good speed

## Support
- Website: https://localaimaster.com
- Email: support@localaimaster.com
