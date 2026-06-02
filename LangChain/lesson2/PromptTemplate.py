from langchain_core.prompts import ChatPromptTemplate
import os
from dotenv import load_dotenv
from langchain.chat_models import init_chat_model
from langchain.messages import HumanMessage,SystemMessage
from langchain_core.prompts import PromptTemplate
load_dotenv(encoding="utf-8",override= True)
#创建模型对象
model = init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=2.0
)
#创建模板
template = PromptTemplate(
    template="你是一个专业的{role}工程师，请回答我的问题给出回答，我的问题是：{question}",
    input_variables=['role', 'question']
)
#填充模板
prompt = template.format(role="Java", question="写一段简单的循环")
model1= model.invoke(prompt)
print(model1.content)


#同样的道理
template1= PromptTemplate(
    template="你是{role},你需要告诉我{question}",
    input_variables=['role', 'question']
)
prompt1= template1.format(role="数学老师", question="1+1=?")
print(type(prompt1))
result= model.invoke(prompt1)
print(result.content)
print(result.content_blocks)




