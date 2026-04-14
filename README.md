# Local AI Automation Scripts

Small Python scripts for automating everyday work with a local Ollama model.

This repo is a growing collection of local-first automation scripts for summarization, code review, entity extraction, email drafting, test generation, and batch document processing.

<p>
  <img src="https://img.shields.io/badge/Ollama-local%20AI-000000?style=for-the-badge">
  <img src="https://img.shields.io/badge/Python-scripts-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Automation-local--first-0B8F60?style=for-the-badge">
  <img src="https://img.shields.io/badge/No%20cloud%20API-required-B3261E?style=for-the-badge">
</p>

## Why Star This

- Practical scripts you can copy into your own workflow.
- Shared config for Ollama URL, model, and output directory.
- Useful categories: documents, code review, extraction, writing, and batch research.
- Good starting point for a personal local AI automation toolbox.

## Quick Start

```bash
git clone https://github.com/raja24790/local-ai-automation-scripts
cd local-ai-automation-scripts

pip install -r requirements.txt
ollama pull llama3.1

python scripts/summarization/summarize_document.py my-report.pdf
```

## Included Scripts

| Category | Script | What it does |
| --- | --- | --- |
| Summarization | `summarize_document.py` | Summarize PDF, DOCX, TXT, and Markdown files. |
| Code Review | `review_file.py` | Review a source file for bugs, security issues, and improvements. |
| Code Review | `generate_tests.py` | Generate unit test ideas/code for a target file. |
| Extraction | `extract_entities.py` | Extract names, dates, amounts, and structured entities. |
| Email | `email_drafter.py` | Draft emails from short bullet points. |
| Research | `batch_summarize.py` | Summarize files in a folder. |

## Configuration

Edit `config/settings.py` or set environment variables:

```bash
OLLAMA_BASE_URL=http://localhost:11434
OLLAMA_MODEL=llama3.1
OUTPUT_DIR=./output
```

## Requirements

- Python 3.10+
- Ollama running locally
- A chat model such as `llama3.1`

## Search Keywords

`local ai automation`, `ollama scripts`, `document summarizer`, `ai code review`, `generate tests with llm`, `entity extraction`, `local llm tools`, `python automation scripts`

## Related

- Flagship local AI stacks: https://github.com/raja24790/ollama-docker-templates
- Website: https://localaimaster.com
