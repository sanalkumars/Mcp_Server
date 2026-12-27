
from fastmcp import FastMCP


mcp = FastMCP(
    name="First running Mcp server"
)


# define the tool

@mcp.tool
def add( a :int,b:int)->int:
    """Accepts two integers and return their sum """
    return a + b

@mcp.tool
def multi( a :int ,b:int) ->int:
    """This tool accepts two integers and return their product"""
    return a * b


# we need to transport this to make it connectable with the llm

# available transport are http , stdio ,streamable-http
mcp.run(transport="streamable-http")
