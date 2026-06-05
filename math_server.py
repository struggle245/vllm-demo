# math_server.py
from mcp.server.fastmcp import FastMCP

# 创建一个名为 "Math" 的 MCP 服务
mcp = FastMCP("Math")

@mcp.tool()
def add(a: int, b: int) -> int:
    """把两个数字相加。"""
    return a + b

@mcp.tool()
def multiply(a: int, b: int) -> int:
    """把两个数字相乘。"""
    return a * b

if __name__ == "__main__":
    # 以 stdio 传输模式运行（适合本地 agent 拉起子进程交互）
    mcp.run(transport="stdio")