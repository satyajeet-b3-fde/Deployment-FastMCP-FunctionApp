"""List and call the calculator tools.

Local:  python test_client.py
Azure:  python test_client.py https://<default-domain>/api/mcp [function-key]
"""
import asyncio
import sys

from fastmcp import Client
from fastmcp.client.transports import StreamableHttpTransport

url = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:7071/api/mcp"
headers = {"x-functions-key": sys.argv[2]} if len(sys.argv) > 2 else {}


async def main():
    async with Client(StreamableHttpTransport(url, headers=headers)) as client:
        print("Tools:", [tool.name for tool in await client.list_tools()])
        for name in ("add", "subtract", "multiply", "divide"):
            result = await client.call_tool(name, {"a": 12, "b": 4})
            print(f"{name}(12, 4) = {result.data}")
        result = await client.call_tool("divide", {"a": 1, "b": 0}, raise_on_error=False)
        print("divide(1, 0) ->", result.content[0].text)


asyncio.run(main())
