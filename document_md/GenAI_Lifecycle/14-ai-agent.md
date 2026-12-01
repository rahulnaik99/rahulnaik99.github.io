# AI Agent Life Cycle

## What it is

An AI agent uses a language model to decide which steps and tools are needed to reach a goal. This cycle covers designing, testing and running it.

## Diagram

```mermaid
flowchart TD
    S0["1. Define task and tools"]
    S1["2. Design workflow and memory"]
    S2["3. Build"]
    S3["4. Evaluate trajectories"]
    S4["5. Add guardrails"]
    S5["6. Deploy"]
    S6["7. Observe"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S3 -.->|redesign| S1
    S6 -.->|new tests| S3
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Define task and tools | Set the goal, limits and allowed actions | Agent specification |
| Design workflow and memory | Choose steps, state and what to remember | Agent design |
| Build | Connect model, tools and logic | Working agent |
| Evaluate trajectories | Check the steps taken as well as the result | Test results |
| Add guardrails | Limit risk and handle errors | Safety controls |
| Deploy | Release gradually | Live agent |
| Observe | Trace actions, cost and failures | Improvements |

## Easy example: a travel booking assistant

1. **Define task and tools:** It can search flights and hotels. Booking needs user approval.
2. **Design workflow and memory:** Ask dates, search, show options, confirm, book. Remember seat preference.
3. **Build:** Connect it to flight search and booking APIs.
4. **Evaluate trajectories:** Verify it searches the correct dates and never books without approval.
5. **Add guardrails:** Set a spending limit, a maximum number of steps and a retry limit.
6. **Deploy:** Offer it to a few users first.
7. **Observe:** It often mixes up date formats, so fix the tool input and add a test.

## Common tools

LangGraph, Spring AI, CrewAI, Model Context Protocol (MCP), Langfuse or LangSmith.

## Common mistakes

- Using an agent where a fixed workflow is enough
- Giving tools more access than needed
- No limit on loops
- Testing only the final answer

## Recap

Keep the task narrow, require approval for risky actions and inspect every step the agent takes.

[Back to index](README.md)
