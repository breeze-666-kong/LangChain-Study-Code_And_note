from langchain.chat_models import init_chat_model
import os
from dotenv import load_dotenv
import asyncio
from langchain.messages import HumanMessage,SystemMessage
load_dotenv(encoding="utf-8",override= True)
model = init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com"
)
questions=[
    "什么是redis?简洁回答，字数控制在100以内",
    "Python的生成器是做什么的？简洁回答，字数控制在100以内",
    "解释一下Docker和Kubernetes的关系?简洁回答，字数控制在100以内"
]
async def async_batch_call():
    response= await model.abatch(questions)
    print(type(response))
    for q,r in zip(questions,response):
        print(f"问题{q}\n回答{r.content}\n===========================")
if __name__ == "__main__":
    asyncio.run(async_batch_call())



