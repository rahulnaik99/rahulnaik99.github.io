# SDLC (Software Development Life Cycle)

## What it is

The overall process of planning, building and maintaining software. It can be followed in sequence (Waterfall) or in short repeated cycles (Agile).

## Diagram

```mermaid
flowchart TD
    S0["1. Requirements"]
    S1["2. Design"]
    S2["3. Build"]
    S3["4. Test"]
    S4["5. Deploy"]
    S5["6. Maintain"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S3 -.->|defects| S2
    S5 -.->|new needs| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Requirements | Find out what users need | Requirement list |
| Design | Plan screens, data and architecture | Design document |
| Build | Write the code | Working code |
| Test | Find and fix defects | Test report |
| Deploy | Release to users | Live app |
| Maintain | Fix bugs and improve | Updates |

## Easy example: building a to-do app

1. **Requirements:** Users want to add, complete and delete tasks.
2. **Design:** Sketch one screen and a task table.
3. **Build:** Create the screen and the save function.
4. **Test:** Check that empty tasks are rejected.
5. **Deploy:** Publish the app.
6. **Maintain:** Users ask for due dates, which starts a new cycle.

## Common tools

Jira, Git, an IDE, test frameworks, CI/CD tools.

## Common mistakes

- Unclear requirements
- Testing only at the end
- Little documentation
- Ignoring maintenance effort

## Recap

Decide what to build, design it, build it, check it, ship it and look after it.

[Back to index](README.md)
