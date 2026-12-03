# Mini RAG Knowledge Assistant

A small, local question-answering prototype that retrieves relevant passages from a Markdown knowledge base using TF-IDF and cosine similarity.

> **What it does:** retrieves evidence relevant to a question and displays the source passages. It does not generate free-form answers with an LLM, so the output stays grounded in the supplied text.

## Features

- Load knowledge from a simple Markdown file.
- Split the knowledge base into searchable chunks.
- Rank chunks using TF-IDF vectorization and cosine similarity.
- Display relevance scores and source labels.
- Run interactively or pass a question as a command-line argument.
- No API key or hosted service required.

## Quick start

```bash
python -m venv .venv
# macOS / Linux
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1

pip install -r requirements.txt
python app.py
```

Ask a single question:

```bash
python app.py "How does retrieval-augmented generation work?"
```

Use a different knowledge file:

```bash
python app.py --knowledge path/to/notes.md "What does the project cover?"
```

## Example

The included knowledge base contains short notes about RAG, embeddings, vector search, and evaluation. Try asking:

- What is retrieval-augmented generation?
- Why are embeddings useful?
- How can a retrieval system be evaluated?

## How it works

1. **Load:** read the Markdown file and split it into non-empty paragraphs.
2. **Vectorize:** convert each passage and the question into TF-IDF vectors.
3. **Rank:** calculate cosine similarity between the question and each passage.
4. **Retrieve:** return the highest-scoring passages with their source and score.

TF-IDF is a lightweight lexical retrieval baseline. It is useful for learning the retrieval part of a RAG pipeline, but unlike embedding-based retrieval it may miss semantically related text that uses different words.

## Run tests

```bash
python -m unittest discover -s tests -v
```

## Tech stack

- Python 3.10+
- scikit-learn
- TF-IDF
- Cosine similarity
- unittest

## Next improvements

- Add sentence-transformer embeddings for semantic retrieval.
- Support multiple files and PDF ingestion.
- Add an LLM generation layer with citations.
- Evaluate retrieval quality with a small question-and-relevant-source dataset.

## Project structure

```text
mini-rag-assistant/
├── app.py
├── knowledge_base.md
├── requirements.txt
├── tests/
│   └── test_app.py
└── README.md
```

---
Built as a compact, API-free introduction to retrieval systems and RAG fundamentals.
