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
        # print("result of toolcall:",result)
    await show(mcp, "add")
        
async def show( server :FastMCP , tool_name:str):
    async with Client(server) as client1:
        tool = None
        for t in await client1.list_tools():
            if t.name == tool_name:
                tool = t
                break
        if tool is None:
            print(f"Tool '{tool_name}' was not found.")
            return
        print(f"Name:{tool.name} , description: {tool.description}")


if __name__ == "__main__":
    asyncio.run(main())
