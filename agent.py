# agent.py
import asyncio

import os
from langchain_mcp_adapters.client import MultiServerMCPClient
from langchain_openai import ChatOpenAI
from langchain.agents import create_agent

# 确保配置了你的 LLM 密钥
os.environ["OPENAI_API_KEY"] = "sk-c64a718f7e9e40a4a23804642f6c87e9"

async def main():
    # 1. 初始化 MCP 客户端，配置你要连接的服务端
    # 如果是本地 stdio 模式，直接配置启动命令
    client= MultiServerMCPClient(
        connections={
            "math_service": {
            "command": "python",
            "args": ["/mnt/data-2/users/jingyu.zhang/project/math_server.py"], # ⚠️注意：请替换成你 math_server.py 的绝对路径
            "transport": "stdio",
        }
        
        
    }) 
        
        # 2. 从 MCP 服务端动态拉取并转换工具
    print("正在连接 MCP 服务端并加载工具...")
    tools = await client.get_tools()
    print(f"成功加载 {len(tools)} 个工具: {[tool.name for tool in tools]}")
        
        # 3. 初始化支持工具调用的大语言模型
    
    model = ChatOpenAI(
        model="deepseek-chat",  # 正确的模型名称
        temperature=0,
        openai_api_key=os.environ["OPENAI_API_KEY"],
        openai_api_base="https://api.deepseek.com/v1",  # DeepSeek API 地址
        timeout=60,
        max_retries=2
    )
        
        # 4. 创建 LangGraph Agent（这里使用内置的 ReAct 智能体图结构）
    agent = create_agent(model, tools)
        
        # 5. 测试运行
    query = "请帮我计算 (3 + 5) 乘以 12 是多少？"
    print(f"\n用户提问: {query}")
        
    inputs = {"messages": [{"role": "user", "content": query}]}
        
        # 异步流式打印图的执行节点和结果
    async for chunk in agent.astream(inputs, stream_mode="values"):
        if "messages" in chunk:
            last_message = chunk["messages"][-1]
            # 打印模型思考和工具调用的返回
            last_message.pretty_print()

if __name__ == "__main__":
    asyncio.run(main())