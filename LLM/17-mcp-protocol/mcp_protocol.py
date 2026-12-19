try:
    from mcp.server.fastmcp import FastMCP  # type: ignore[import-not-found]
except ModuleNotFoundError as exc:
    raise RuntimeError(
        "The MCP SDK is missing. Install it with: python -m pip install mcp"
    ) from exc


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
