#此为更专业的编写
import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_openai import ChatOpenAI
from langchain_core.exceptions import LangChainException
import logging
load_dotenv(encoding='utf-8',override=True)
#日志
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)


def init_chat_model1() -> ChatOpenAI:
    api_key=os.getenv('DEEPSEEK_API_KEY')
    if api_key is None:
        raise ValueError("环境变量问题")
    llm=ChatOpenAI( model="deepseek-v4-pro",
        api_key=os.getenv('DEEPSEEK_API_KEY'),
        base_url="https://api.deepseek.com")
    return llm
def main():
    try:
        llm=init_chat_model1()
        logger.info("LLM客户端初始化成功")
        question = "你是谁"
        response = llm.invoke(question)
        logger.info(f"问题: {question}")
        logger.info(f"回答: {response.content}")
        print("===========================")
        liu_llm= llm.stream("你能做什么")
        for chunk in liu_llm:
            print(chunk.content, end="", flush=True)
    except ValueError as e:
        logger.error(f"配置错误：{str(e)}")
    except LangChainException as e:
        logger.error(f"模型调用失败：{str(e)}")
    except Exception as e:
        logger.error(f"未知错误：{str(e)}")


if __name__ == "__main__":
    main()
