from fastmcp import FastMCP

# 初始化mcp
mcp = FastMCP("math")

# mcp tools
@mcp.tool()
def add(a:float, b:float) -> float:
    """Add two numbers"""
    return a + b

@mcp.tool()
def sub(a:float, b:float) -> float:
    """Subtract two numbers"""
    return a - b

@mcp.tool()
def mul(a:float, b:float) -> float:
    """Multiply two numbers"""
    return a * b

@mcp.tool()
def div(a:float, b:float) -> float:
    """Divide two numbers"""
    return a / b

@mcp.tool()
def pow(a:float, b:float) -> float:
    """Raise a number to a power"""
    return a ** b

# 启动mcp服务，通信方式设置为stdio
if __name__ == "__main__":
    mcp.run(transport="stdio")