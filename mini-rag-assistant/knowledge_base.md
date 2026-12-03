# Mini Knowledge Base

## Retrieval-augmented generation

Retrieval-augmented generation, often called RAG, is a pattern that retrieves relevant information from an external knowledge source before a language model generates a response. Retrieval can help ground responses in specific documents and make it easier to trace supporting evidence.

## Text embeddings

An embedding is a numerical representation of text. Embedding models map text into vectors so that related pieces of text can be compared by their positions in a vector space. Semantic retrieval systems commonly use embeddings to find passages with similar meaning, even when they do not share the exact same words.

## Vector search

Vector search compares a query vector with stored document vectors. Cosine similarity is one common measure; it compares the angle between two vectors. A larger cosine similarity generally indicates that two vectors point in a more similar direction.

## TF-IDF retrieval

TF-IDF stands for term frequency-inverse document frequency. It represents text using weighted word features. Words that occur often in one passage but are less common across the collection receive more weight. TF-IDF is fast and simple, but it is primarily lexical: it can miss related passages that use different vocabulary.

## Evaluating retrieval

Retrieval quality can be evaluated with a labelled set of questions and relevant passages. Precision at k measures how many of the top k retrieved passages are relevant. Recall at k measures how many of the known relevant passages appear in the top k results. Human review is also useful for checking whether retrieved evidence actually supports an answer.

## Responsible use

A retrieval score is a ranking signal, not proof that a passage is correct. Users should inspect the source text, check whether it supports the question, and avoid treating similarity scores as confidence or truth probabilities.
