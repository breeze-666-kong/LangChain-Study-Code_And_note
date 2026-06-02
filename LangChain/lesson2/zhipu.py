
from langchain_community.chat_models import ChatZhipuAI
from langchain.messages import AIMessage, HumanMessage, SystemMessage
from dotenv import load_dotenv
import os

load_dotenv(override=True)

chat = ChatZhipuAI(
    model="glm-4",
    temperature=0.5,
)
messages = [
    SystemMessage(content="你是一名专业的翻译家，可以将用户的中文翻译为英文。"),
    HumanMessage(content="我喜欢编程。"),
]
result = chat.invoke(messages)
print(type( result))
print(result.content)