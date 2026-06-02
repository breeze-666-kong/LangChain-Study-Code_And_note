from langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from loguru import logger
import os
from langchain_ollama import ChatOllama
model= ChatOllama(base_url="http://127.0.0.1:11434", model="qwen:4b",reasoning= False)
# model= init_chat_model(
#     model="deepseek-v4-pro",
#     model_provider="openai",
#     api_key=os.getenv("DEEPSEEK_API_KEY"),
#     base_url="https://api.deepseek.com",
#     temperature=2.0
# )
prompt1 = ChatPromptTemplate.from_messages([
    ("system", "你是一个知识渊博的计算机专家，请用中文简短回答"),
    ("human", "请简短介绍什么是{topic}")
])
parser1 = StrOutputParser()
chain1= prompt1|model|parser1
prompt2 = ChatPromptTemplate.from_messages([
    ("system", "你是一个翻译助手，将用户输入内容翻译成英文"),
    ("human", "{input}")
])
parser2 = StrOutputParser()
chain2 = prompt2 | model | parser2
full_chain= chain1|(lambda content: {"input": content}) |chain2
result = full_chain.invoke({"topic": "langchain"})
logger.info(result)