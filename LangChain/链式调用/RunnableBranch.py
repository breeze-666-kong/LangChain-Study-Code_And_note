import os
from dotenv import load_dotenv
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.chat_models import init_chat_model
from langchain_core.runnables import RunnableBranch
from loguru import logger

load_dotenv(encoding="utf-8",override=True)
model= init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=2.0
)

english_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个英语老师"),
    ("human", "{query}")
])
korean_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个韩语老师"),
    ("human", "{query}")
])
japanese_prompt = ChatPromptTemplate.from_messages([
    ("system", "你是一个日语老师"),
    ("human", "{query}")
])
def language_dertermine(inputs):
    query= inputs["query"]
    if "英语" in query:
        return "english"
    elif "韩语" in query:
        return "korean"
    elif "日语" in query:
        return "japanese"
def default_handler(x):
    return "无法判断语言"
parser=StrOutputParser ()
chain= RunnableBranch(
    (lambda x : language_dertermine(x)=="english",
    english_prompt | model | parser),
    (lambda x : language_dertermine(x)=="korean",
    korean_prompt | model | parser),
    (lambda x : language_dertermine(x)=="japanese",
    japanese_prompt | model | parser),
    default_handler
)
test_queries = [
    {'query': '请你用韩语翻译这句话:"见到你很高兴"'},
    {'query': '请你用日语翻译这句话:"见到你很高兴"'},
    {'query': '请你用英语翻译这句话:"见到你很高兴"'}
]

for query_input in test_queries:

    # 判断使用哪个提示词
    lang = language_dertermine(query_input)
    logger.info(f"检测到语言类型: {lang}")

    # 根据语言类型选择对应的提示词并格式化
    if lang == "japanese":
        chatPromptTemplate = japanese_prompt
    elif lang == "korean":
        chatPromptTemplate = korean_prompt
    else:
        chatPromptTemplate = english_prompt

    #print(query_input) # {'query': '请你用英语翻译这句话:"见到你很高兴"'}

    # 格式化提示词并打印
    formatted_messages = chatPromptTemplate.format_messages(**query_input)
    logger.info("格式化后的提示词:")
    for msg in formatted_messages:
        logger.info(f"[{msg.type}]: {msg.content}")

    # 执行链
    result = chain.invoke(query_input)
    logger.info(f"输出结果: {result}\n")







