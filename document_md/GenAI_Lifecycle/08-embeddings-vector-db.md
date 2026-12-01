# Embeddings and Vector Database Life Cycle

## What it is

Embeddings turn content into numbers that capture meaning. A vector database stores them and finds similar items.

## Diagram

```mermaid
flowchart TD
    S0["1. Prepare content"]
    S1["2. Choose model"]
    S2["3. Embed"]
    S3["4. Index"]
    S4["5. Query"]
    S5["6. Evaluate"]
    S6["7. Maintain"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S5 -.->|try another| S1
    S6 -.->|re-embed| S2
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Prepare content | Clean text and add metadata | Search documents |
| Choose model | Pick an embedding model on your own queries | Chosen model |
| Embed | Convert content to vectors | Embeddings |
| Index | Store vectors and metadata | Vector index |
| Query | Embed the question and search | Ranked results |
| Evaluate | Measure retrieval quality | Scores |
| Maintain | Add, update, delete and re-embed | Current index |

## Easy example: searching a product catalogue by meaning

1. **Prepare content:** Combine each product's name, description and category.
2. **Choose model:** Test whether 'shoes for rain' finds waterproof footwear.
3. **Embed:** Create a vector for every product.
4. **Index:** Save category and price for filtering.
5. **Query:** Return the closest products under the chosen price.
6. **Evaluate:** Check how often the right product is in the top five.
7. **Maintain:** Remove discontinued items; re-embed everything if the model changes.

## Common tools

Sentence Transformers, FAISS, Chroma, Qdrant, pgvector.

## Common mistakes

- Mixing vectors from different models
- No metadata filters
- Never deleting old items
- Ignoring exact-match needs such as product codes

## Recap

Search by meaning, measure the results and keep the index in step with the source data.

[Back to index](README.md)
