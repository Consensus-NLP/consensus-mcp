# Consensus MCP examples

## Python client

[`python_client.py`](python_client.py) connects to the hosted Consensus MCP server (`https://mcp.consensus.app/mcp`) with the [official MCP Python SDK](https://github.com/modelcontextprotocol/python-sdk), lists its tools, and runs a `search`. Use it as a starting point for your own agent, or to check your API key works.

```bash
pip install "mcp>=2"
export CONSENSUS_API_KEY="your-key"   # create one at https://consensus.app/api-mcp
python python_client.py "Does creatine improve cognition?"
```

The key is sent as `Authorization: Bearer <key>`. MCP calls share one monthly pool with the [Consensus API](https://github.com/Consensus-NLP/consensus-api).

Calling the API directly instead of over MCP? See the [Consensus API Python examples](https://github.com/Consensus-NLP/consensus-api/tree/main/examples).
