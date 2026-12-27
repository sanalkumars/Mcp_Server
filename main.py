from fastmcp import Client, FastMCP
import asyncio

mcp = FastMCP(name="First MCP Server")


@mcp.tool
def sum(a: int, b: int) -> int:
    """Accept two integers and return their sum."""
    return a + b


async def main():
    async with Client(mcp) as client:
        # print("Protocol version:", client.protocol_version)
        # tools = await client.list_tools()
        # print("Available tools:",tools)

        # how to call a tool
        result  = await client.call_tool("sum",{ "a":5,"b":10})
        print("result of toolcall:",result)
        


if __name__ == "__main__":
    asyncio.run(main())