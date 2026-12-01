# MCP Server Life Cycle

## What it is

The Model Context Protocol (MCP) is an open standard that connects AI applications to tools and data. A server can offer tools, resources and prompts. This is the development cycle of a server. The 2026-07-28 specification makes the protocol stateless, with stdio for local use and Streamable HTTP for remote use.

## Diagram

```mermaid
flowchart TD
    S0["1. Design"]
    S1["2. Build"]
    S2["3. Secure"]
    S3["4. Test"]
    S4["5. Deploy"]
    S5["6. Monitor"]
    S6["7. Version"]
    S0 --> S1
    S1 --> S2
    S2 --> S3
    S3 --> S4
    S4 --> S5
    S5 --> S6
    S3 -.->|redesign| S0
    S5 -.->|improve| S0
```

Dotted arrows show feedback loops or supporting links.

## Stages

| Stage | What happens | Output |
|-------|--------------|--------|
| Design | Choose tools, inputs, outputs and permissions | Tool contract |
| Build | Implement with an official SDK | Server |
| Secure | Authenticate, authorise and validate input | Access controls |
| Test | Check the tool alone and with a model | Test results |
| Deploy | Run locally or as a remote service | Available server |
| Monitor | Track calls, errors and misuse | Logs and metrics |
| Version | Change and deprecate carefully | New version |

## Easy example: a tool server that returns order status

1. **Design:** A tool named get_order_status takes an order ID.
2. **Build:** The tool looks up the order and returns its status.
3. **Secure:** A user can read only their own orders.
4. **Test:** Ask 'where is my order?' and check the right tool and ID are used.
5. **Deploy:** Host it over Streamable HTTP.
6. **Monitor:** The model often sends a wrong ID format, so improve the description.
7. **Version:** Add delivery date without breaking current users.

## Common tools

Official MCP SDKs, MCP Inspector, an API gateway, OpenTelemetry.

## Common mistakes

- Vague tool names and descriptions
- Too many tools
- Trusting model-supplied input
- Building new work on deprecated features such as the old HTTP+SSE transport

## Recap

A good MCP tool is narrow, clearly described and secured on the server side.

[Back to index](README.md)
