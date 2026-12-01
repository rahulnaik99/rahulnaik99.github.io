# RAG Life Cycle

## What it is

Retrieval-Augmented Generation (RAG) finds relevant text in your documents and gives it to a language model to answer from.

## Diagram

```mermaid
flowchart TD
    subgraph IDX["Indexing (done in advance)"]
        A["Ingest documents"] --> B["Chunk"] --> C["Embed"] --> D[("Vector index")]
    end
    subgraph QRY["Answering (for each question)"]
        Q["User question"] --> R["Retrieve chunks"] --> G["Generate answer"] --> E["Evaluate"]
    end
    D --> R
    E -.->|refresh or fix| A
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Ingest | Load and clean documents | Clean text |
| Chunk | Split text into small passages | Chunks |
| Embed | Turn each chunk into a vector | Embeddings |
| Index | Store vectors for search | Search index |
| Retrieve | Find chunks relevant to the question | Top passages |
| Generate | Answer using those passages | Answer with source |
| Evaluate | Check retrieval and answer quality | Scores |
| Refresh | Re-index when documents change | Current index |

## Easy example: answering questions from a company leave policy

1. **Ingest:** Load the leave policy PDF.
2. **Chunk:** Split it by section, such as sick leave and holidays.
3. **Embed:** Each section becomes a list of numbers that captures its meaning.
4. **Index:** Save them in a vector database with the section name.
5. **Retrieve:** 'How many sick days do I get?' returns the sick leave section.
6. **Generate:** The model replies with the number of days stated in the section and cites it.
7. **Evaluate:** Verify the right section was found and the answer matches it.
8. **Refresh:** The policy is updated, so replace the old chunks.

## Common tools

LangChain or LlamaIndex, Chroma, FAISS, pgvector or Qdrant, Ragas.

## Common mistakes

- Chunks that are too large or cut mid-idea
- Using different embedding models for documents and questions
- Leaving outdated documents in the index
- Showing users documents they may not access

## Recap

Good retrieval comes first: the model cannot answer well from the wrong passage.

[Back to index](README.md)
