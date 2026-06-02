from langchain.chat_models import init_chat_model
from dotenv import load_dotenv
import os


load_dotenv(encoding="utf-8",override= True)
print(f"API Key: {os.getenv('DEEPSEEK_API_KEY')}")
model= init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv('DEEPSEEK_API_KEY'),
    base_url="https://api.deepseek.com"     )
print(model.invoke("你能干什么").content)

