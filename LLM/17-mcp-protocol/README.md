# 17. MCP Protocol (Model Context Protocol)

Tool calling lets a model request an action. The Model Context Protocol (MCP) standardizes how an AI application discovers and communicates with tools and other context provided by external servers. It is an integration protocol, not a replacement for the model's tool-calling capability.

## Host, client, and server

An MCP connection has three parts:

- **Host**: the AI application, such as a desktop assistant or an IDE.
- **MCP client**: the component inside the host that manages a connection to one MCP server. A host may create a separate client for each server.
- **MCP server**: a program that exposes tools, resources, or prompt templates to clients.

The model does not connect to the server directly. The host gives the model relevant descriptions, receives its request, and routes that request through the appropriate client.

## What servers can expose

- **Tools** let a model request an operation, such as `get_account_balance`.
- **Resources** provide context the application can read, such as a file or a record.
- **Prompts** are reusable templates that an application or user can select.

MCP messages use JSON-RPC 2.0. A client can call `tools/list` to discover available tools and their input schemas. When a model requests one, the host routes it through the client using `tools/call`; the server runs it and returns a result. Resources and prompts have corresponding discovery and read/get operations.

## Transports

- **stdio** connects a host to a local server process.
- **Streamable HTTP** connects a client to a remote server.

## MCP and tool calling

The model still decides whether it needs a tool and what arguments to request. MCP gives the host a standard way to find tools and route those requests to servers. Without a shared protocol, each host and server would need its own integration; MCP lets many hosts and servers interoperate through the same interface.

## Security

MCP standardizes communication, not trust. Remote HTTP servers may use OAuth, but hosts and servers still need authentication, least-privilege scopes, authorization, audit logging, and rate limits. Treat tool results as untrusted data because they may contain prompt injection. Require human approval for sensitive write actions, such as transfers.

## FastMCP example

The example in [`mcp_protocol.py`](mcp_protocol.py) exposes a typed, read-only demo tool. FastMCP uses the function signature and docstring to build the tool's input schema and description, which the host can present to the model. The balance is hard-coded demo data; the example does not connect to a bank.

```python
from mcp.server.fastmcp import FastMCP

mcp = FastMCP("bank-demo")
DEMO_BALANCES = {"demo-001": "$14,500.00"}


@mcp.tool()
def get_account_balance(account_id: str) -> str:
    """Return the demo balance for an account ID."""
    balance = DEMO_BALANCES.get(account_id)
    if balance is None:
        return f"No demo balance found for account {account_id}."
    return f"Balance for account {account_id}: {balance}"


if __name__ == "__main__":
    mcp.run()
```

Run the local server with `python mcp_protocol.py`. FastMCP uses stdio by default for this example.

## Key idea

Tool calling is how a model asks for an action; MCP is a standard way for an application to discover and reach tools exposed by servers.
