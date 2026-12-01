# Multi-Agent System Life Cycle

## What it is

Building a system where several agents with separate roles work together. Use it only when one agent is not enough.

## Diagram

```mermaid
flowchart TD
    S0["1. Justify"]
    S1["2. Define roles"]
    S2["3. Orchestration"]
    S3["4. Build"]
    S4["5. Evaluate"]
    S5["6. Deploy"]
    S6["7. Observe"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S4 -.->|redesign| S2
    S6 -.->|new tests| S4
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Justify | Check that multiple agents are needed | Decision |
| Define roles | Give each agent a job, tools and limits | Role specifications |
| Orchestration | Choose how work moves and what state is shared | Workflow design |
| Build | Implement agents and handoffs | Working system |
| Evaluate | Test each agent and the whole flow | Test results |
| Deploy | Release with limits | Live system |
| Observe | Trace handoffs and failures | Improvements |

## Easy example: planner, researcher and writer agents creating a report

1. **Justify:** Research and writing need different instructions and tools.
2. **Define roles:** Planner splits the topic, researcher gathers facts, writer drafts.
3. **Orchestration:** Planner, then researcher, then writer, sharing one list of findings.
4. **Build:** Each agent returns output in a fixed format.
5. **Evaluate:** Check that every claim in the report has a finding behind it.
6. **Deploy:** Cap the steps, time and cost per report.
7. **Observe:** The researcher repeats searches, so share its search history.

## Common tools

LangGraph, CrewAI, AutoGen, the Agent2Agent (A2A) protocol, Langfuse.

## Common mistakes

- Too many agents
- Vague handoffs
- Endless loops between agents
- No way to see which agent caused an error

## Recap

Begin with one agent. Split only for a clear reason, and make every handoff visible.

[Back to index](README.md)
