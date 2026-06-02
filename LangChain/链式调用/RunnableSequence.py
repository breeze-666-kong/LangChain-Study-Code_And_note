import os
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
from loguru import logger

load_dotenv(encoding="utf-8",override=True)
model= init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=2.0
)

chat_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个{role}，请简短回答我提出的问题"),
    ("human", "请回答:{question}")
])
parser= StrOutputParser()
chain= chat_prompt|model|parser
result= chain.invoke({"role":"语文老师","question":"静夜思的作者是谁"})
logger.info(result)