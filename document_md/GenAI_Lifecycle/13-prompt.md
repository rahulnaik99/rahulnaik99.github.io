# Prompt Life Cycle

## What it is

Treating prompts like code: write, test, version, release and monitor them.

## Diagram

```mermaid
flowchart TD
    S0["1. Draft"]
    S1["2. Test"]
    S2["3. Refine"]
    S3["4. Version"]
    S4["5. Release"]
    S5["6. Monitor"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S2 -.->|retest| S1
    S5 -.->|new cases| S1
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Draft | Write the first prompt | Prompt draft |
| Test | Run it against a fixed set of inputs | Scores and failures |
| Refine | Fix the failures | Better prompt |
| Version | Save the prompt with its results | Tagged version |
| Release | Use it in the application | Live prompt |
| Monitor | Watch real outputs | Feedback |

## Easy example: improving a product description prompt

1. **Draft:** 'Write a description for this water bottle.'
2. **Test:** Results are too long and invent features.
3. **Refine:** 'Write 40 words using only the listed features, for gym users.'
4. **Version:** Store it as version 2 with its test scores.
5. **Release:** The shop's listing page uses version 2.
6. **Monitor:** A seller reports a wrong claim; add that product to the tests.

## Common tools

Git, promptfoo, Langfuse, LangSmith.

## Common mistakes

- Testing on only one input
- Changing prompt and model at the same time
- Editing the live prompt without a version
- Vague instructions with no audience or format

## Recap

A prompt is finished only when it passes its tests, and the tests grow with every failure.

[Back to index](README.md)
