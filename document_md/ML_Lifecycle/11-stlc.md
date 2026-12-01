# STLC (Software Testing Life Cycle)

## What it is

The planned sequence of testing activities within software development.

## Diagram

```mermaid
flowchart TD
    S0["1. Requirement analysis"]
    S1["2. Test planning"]
    S2["3. Test design"]
    S3["4. Environment setup"]
    S4["5. Execution"]
    S5["6. Closure"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S4 -.->|retest| S4
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Requirement analysis | Decide what must be tested | Testable requirements |
| Test planning | Set scope, effort, tools and roles | Test plan |
| Test design | Write test cases and data | Test cases |
| Environment setup | Prepare systems and accounts | Ready environment |
| Execution | Run tests and log defects | Results and defects |
| Closure | Summarise results and lessons | Test summary |

## Easy example: testing a login page

1. **Requirement analysis:** Users log in with email and password; the account locks after five failures.
2. **Test planning:** Test in two browsers and automate the main flows.
3. **Test design:** Valid login, wrong password, empty fields, sixth attempt.
4. **Environment setup:** Create test users on a staging server.
5. **Execution:** The account does not lock, so a defect is raised and retested after the fix.
6. **Closure:** Report coverage, open defects and what to automate next.

## Common tools

Playwright, Selenium, pytest, Postman, Jira.

## Common mistakes

- Starting to write tests late
- Testing only the successful path
- Unstable test data
- Automating flows that change constantly

## Recap

Know what to test, plan it, prepare it, run it and report it.

[Back to index](README.md)
