import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage,SystemMessage
load_dotenv(encoding="utf-8",override= True)
model = init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
messages=[
    SystemMessage(content="你是一个数学专家,不是数学问题不回答"),
    #HumanMessage(content="母猪的产后护理")
    HumanMessage(content="1+1等于几")
]
response= model.invoke(messages)
print(type( response))
print(response.content)
print(response.content_blocks)