# India SKU Register MCP

Official hosted [Model Context Protocol](https://modelcontextprotocol.io/) server.

- MCP URL: `https://indiaskuregister.com/mcp`
- Transport: Streamable HTTP
- Auth: OAuth 2.1. Rs 50 free credit, then Rs 0.50 per successful data call.
- Docs: https://indiaskuregister.com/api
- Guide: https://indiaskuregister.com/llms.txt
- OpenAPI / API: https://indiaskuregister.com/api/v1/openapi.json
- Live version: 0.2.0

## Connect

```json
{
  "mcpServers": {
    "indiaskuregister": {
      "url": "https://indiaskuregister.com/mcp"
    }
  }
}
```

Claude Code:

```bash
claude mcp add --transport http indiaskuregister https://indiaskuregister.com/mcp
```

## What it does

MCP to find Indian manufacturers, dealers and SKUs: 2.01 crore suppliers, 1.34 crore products. Verify GSTIN, HSN and part numbers. v0.2.0.

This repository is a listing and starter wrapper. The server itself runs at the URL above.

## Registry

Official MCP Registry name: `com.indiaskuregister/mcp`
