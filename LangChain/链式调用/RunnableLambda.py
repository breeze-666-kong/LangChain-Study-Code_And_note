from langchain_ollama import ChatOllama
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnableLambda
from loguru import logger
import os

model= ChatOllama(base_url="http://127.0.0.1:11434", model="qwen:4b",reasoning= False)
prompt1 = ChatPromptTemplate.from_messages([
    ("system", "你是一个知识渊博的计算机专家，请用中文简短回答"),
    ("human", "请简短介绍什么是{topic}")
])
# 并行链1解析器
parser1 = StrOutputParser()
# 并行链1：生成中文结果
chain1 = prompt1 | model | parser1

prompt2 = ChatPromptTemplate.from_messages([
    ("system", "你是一个知识渊博的计算机专家，请用英文简短回答"),
    ("human", "请简短介绍什么是{topic}")
])
parser2 = StrOutputParser()
chain2= prompt2 | model | parser2

def debug_print(x):
    logger.info(f"中间结果:{x}")
    return {"topic": x}
debug_node= RunnableLambda(debug_print)
full_chain = chain1 | debug_node | chain2

result1 = full_chain.invoke({"topic": "langchain"})
logger.info(f"最终结果111:{result1}")












