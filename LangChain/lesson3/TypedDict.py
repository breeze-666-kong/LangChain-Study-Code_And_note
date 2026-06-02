import os
from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
from typing import TypedDict,Annotated
from pydantic import Field,BaseModel
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser,PydanticOutputParser
from loguru import logger

load_dotenv(encoding='utf-8',override=True)
llm= init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=2.0
)

class Animal(TypedDict):
    name:Annotated[str,"动物名称"]
    emoji:Annotated[str,"动物emoji表情"]
class AnimalList(TypedDict):
    animals:Annotated[list[Animal],"动物和表情列表"]

messages= [{"role":"system","content":"生成三种动物,以及他们的emoji表情"}]

llm_with_structured_output= llm.with_structured_output(AnimalList)
result= llm_with_structured_output.invoke(messages)
print(result)





