"""Call the hosted Consensus MCP server from Python.

Connects to https://mcp.consensus.app/mcp over Streamable HTTP with the
official MCP Python SDK, lists the server's tools, and runs one search.

    pip install "mcp>=2"
    export CONSENSUS_API_KEY="your-key"   # from https://consensus.app/api-mcp
    python python_client.py "Does creatine improve cognition?"

Each call counts toward your plan's monthly pool, shared with the API.
"""

import asyncio
import os
import sys

from mcp import ClientSession
from mcp.client.streamable_http import create_mcp_http_client, streamable_http_client

SERVER_URL = "https://mcp.consensus.app/mcp"


async def main(query: str) -> None:
    api_key = os.environ.get("CONSENSUS_API_KEY")
    if not api_key:
        sys.exit("Set CONSENSUS_API_KEY (create one at https://consensus.app/api-mcp).")
    headers = {"Authorization": f"Bearer {api_key}"}

    async with create_mcp_http_client(headers=headers) as http_client:
        async with streamable_http_client(SERVER_URL, http_client=http_client) as streams:
            read_stream, write_stream = streams[0], streams[1]
            async with ClientSession(read_stream, write_stream) as session:
                await session.initialize()

                tools = await session.list_tools()
                print("Tools:", ", ".join(tool.name for tool in tools.tools))
                print()

                result = await session.call_tool("search", {"query": query})
                for block in result.content:
                    if getattr(block, "type", None) == "text":
                        print(block.text)


if __name__ == "__main__":
    asyncio.run(main(" ".join(sys.argv[1:]) or "Does creatine improve cognition?"))
