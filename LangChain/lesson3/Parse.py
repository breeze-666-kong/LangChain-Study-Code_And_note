from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder
import os
from  langchain.chat_models import init_chat_model
from langchain_core.output_parsers import StrOutputParser,JsonOutputParser
import logging
load_dotenv(encoding="utf-8",override= True)
logging.basicConfig(level=logging.INFO, format="%(asctime)s - %(levelname)s - %(message)s")
logger = logging.getLogger(__name__)
model = init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=2.0
)
tem= ChatPromptTemplate.from_messages([
    ("system", "你是{role},请以JSON格式回答我"),
    ("human", "{question}")
])

prompt1= tem.format(role="数学老师", question="1+1=?")

model1= model.invoke(prompt1)
print(model1)
print("=============================")
parse= JsonOutputParser()
print(type(parse))
a= parse.invoke(model1)
print(a)

#get_format_instructions()
from pydantic import BaseModel,Field
class Person(BaseModel):
    """
    定义一个新闻结构化的数据模型类
    属性:
        time (str): 新闻发生的时间
        person (str): 新闻涉及的人物
        event (str): 发生的具体事件
    """
    time: str = Field(description="时间") #
    person: str = Field(description="人物")
    event: str = Field(description="事件")
parse1= JsonOutputParser(pydantic_object= Person)
format_instruction= parse1.get_format_instructions()
chat_promat= ChatPromptTemplate([
    ("system", "你是一个新闻编辑，请以JSON格式回答我"),
    ("human", "生成一个{topic}的新闻,{format_instruction}")
])
promat= chat_promat.format(topic="中国与美国", format_instruction=format_instruction)
model2= model.invoke(promat)
print(model2.content)
print("==========================")
response1= parse1.invoke(model2)
print(response1)










