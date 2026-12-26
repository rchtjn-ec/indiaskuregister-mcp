"""Starter helper for the hosted India SKU Register MCP server."""

MCP_URL = "https://indiaskuregister.com/mcp"
DOCS = "https://indiaskuregister.com/api"


def main() -> None:
    print("India SKU Register is a hosted MCP server.")
    print("Add this URL in Claude, ChatGPT, Cursor or any Streamable HTTP client:")
    print(MCP_URL)
    print("Docs:", DOCS)


if __name__ == "__main__":
    main()
