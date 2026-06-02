from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
from  langchain.chat_models import init_chat_model
load_dotenv(encoding="utf-8",override= True)
model = init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=2.0
)
tem1=  ChatPromptTemplate (
    [
        ("system","你是一个{role}"),
        ("human","{question}")
    ]
)
#result = tem1.format(role="Java", question="写一段简单的循环")
result= tem1.format(**{"role":"Java", "question":"写一段简单的循环"})
result1 = ChatPromptTemplate.from_messages([
    ("system", "你是{role}"),
    ("human", "{question}")
])
prompt_value2 = result1.invoke({"role": "python开发工程师", "question": "堆排序怎么写"})
print(type(prompt_value2))
print(type(prompt_value2.to_messages()))
# 输出生成的提示内容
print(prompt_value2.to_string())
print(result1)
print(result)
model1= model.invoke(result)
print(model1)