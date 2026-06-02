import json

from langchain.chat_models import init_chat_model
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
from langchain_mcp_adapters.client import MultiServerMCPClient
from loguru import logger
import asyncio
from langchain_classic.agents import AgentExecutor, create_openai_tools_agent
from openai import api_key, base_url


def load_server(file_path: str="mcp.json"):
    logger.info(f"加载配置文件{file_path}")
    with open(file_path, "r",encoding="utf-8") as f:
        config = json.load(f)
        logger.info(f"配置文件{file_path}加载成功,类型为:{type(config)},类型:{type(config.get('mcpServers', {}))},内容:{config.get('mcpServers', {})}")
        return config.get("mcpServers", {})
async def run_server():
    """
    该函数会：
    1. 加载 MCP 服务器配置；
    2. 初始化 MCP 客户端并获取工具；
    3. 创建基于 deepseek 的语言模型和代理；
    4. 启动命令行聊天循环；
    5. 在退出时清理资源。
    :return:
    """
    servers = load_server()
    mcp_client= MultiServerMCPClient(servers)
    tools = await mcp_client.get_tools()
    logger.info(f"工具列表:{tools},{len(tools)}个工具,{[t.name for t in tools]}")

    llm = init_chat_model(
        model="qwen-plus",
        model_provider="openai",
        api_key="sk-14fd29f4451449cbb013458844d60fa3",
        base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
    )
    logger.info("模型对象成功")
    prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个有用的助手，需要使用提供的工具来完成用户请求。"),
    ("user", "{input}"),
    MessagesPlaceholder(variable_name="agent_scratchpad"),
            ])
    logger.info("提示词对象成功")
    agent = create_openai_tools_agent(llm, tools, prompt)
    agent_executor = AgentExecutor(
        agent=agent,
        tools=tools,
        verbose=True,
        handle_parsing_errors="解析用户请求失败，请重新输入清晰的指令"
    )
    logger.info("智能体对象成功")
    logger.info("\n🤖 MCP Agent 已启动，请先输入一个提问给(LLM+MCP)，输入 'quit' 退出")
    while True:
        user_input = input("\n你: ").strip()
        if user_input.lower() == "quit":
            break
        try:
            result = await agent_executor.ainvoke({"input": user_input})
            print(f"\nAI: {result['output']}")
        except Exception as exc:
            logger.error(f"\n⚠️  出错: {exc}")


    logger.info("🧹 会话已结束，Bye!")

if __name__ == "__main__":
    # 启动异步事件循环并运行聊天代理
    asyncio.run(run_server())
























