"""A tiny, local retrieval assistant using TF-IDF and cosine similarity."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path
from typing import Iterable

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


@dataclass(frozen=True)
class Passage:
    """A searchable text passage and its source label."""

    source: str
    text: str


@dataclass(frozen=True)
class SearchResult:
    """A retrieved passage with a similarity score."""

    passage: Passage
    score: float


def split_documents(text: str, source: str = "knowledge_base.md") -> list[Passage]:
    """Split Markdown text into non-empty paragraph-sized passages."""
    chunks = [part.strip() for part in text.split("\n\n") if part.strip()]
    return [Passage(source=source, text=chunk) for chunk in chunks]


def load_knowledge(path: Path) -> list[Passage]:
    """Read a Markdown knowledge file and return its passages."""
    if not path.exists():
        raise FileNotFoundError(f"Knowledge file not found: {path}")
    return split_documents(path.read_text(encoding="utf-8"), source=path.name)


def retrieve(
    question: str,
    passages: Iterable[Passage],
    top_k: int = 3,
) -> list[SearchResult]:
    """Return the top passages ranked by TF-IDF cosine similarity."""
    items = list(passages)
    if not question.strip():
        raise ValueError("Please enter a non-empty question.")
    if top_k < 1:
        raise ValueError("top_k must be at least 1.")
    if not items:
        return []

    texts = [item.text for item in items]
    vectorizer = TfidfVectorizer(stop_words="english", ngram_range=(1, 2))
    matrix = vectorizer.fit_transform(texts + [question])
    scores = cosine_similarity(matrix[-1], matrix[:-1]).ravel()

    ranked_indices = sorted(
        range(len(items)), key=lambda index: float(scores[index]), reverse=True
    )
    return [
        SearchResult(passage=items[index], score=float(scores[index]))
        for index in ranked_indices[:top_k]
        if scores[index] > 0
    ]


def answer_question(question: str, passages: Iterable[Passage], top_k: int = 3) -> str:
    """Format retrieved evidence; deliberately does not invent an LLM answer."""
    results = retrieve(question, passages, top_k=top_k)
    if not results:
        return "I couldn't find a relevant passage in the knowledge base."

    lines = ["Retrieved evidence (ranked by text similarity):"]
    for rank, result in enumerate(results, start=1):
        lines.append(
            f"\n{rank}. {result.passage.source} "
            f"(similarity: {result.score:.3f})\n{result.passage.text}"
        )
    lines.append(
        "\nNote: these are source excerpts, not a generated answer. "
        "Check the passages before relying on them."
    )
    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Ask questions against a local Markdown knowledge base."
    )
    parser.add_argument(
        "question", nargs="?", help="Question to search for (omit for interactive mode)."
    )
    parser.add_argument(
        "--knowledge",
        type=Path,
        default=Path(__file__).with_name("knowledge_base.md"),
        help="Path to a Markdown knowledge file.",
    )
    args = parser.parse_args()

    passages = load_knowledge(args.knowledge)
    if args.question:
        print(answer_question(args.question, passages))
        return

    print("Mini RAG Knowledge Assistant")
    print("Ask a question, or type 'exit' to quit.\n")
    while True:
        try:
            question = input("You: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nGoodbye!")
            break
        if question.lower() in {"exit", "quit"}:
            print("Goodbye!")
            break
        if question:
            print(answer_question(question, passages))
            print()


if __name__ == "__main__":
    main()
