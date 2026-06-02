from langchain_ollama import ChatOllama


model= ChatOllama(base_url="http://127.0.0.1:11434", model="qwen:4b",reasoning= False)
question= [
    "你是谁",
    "1+1等于几",
    "简单介绍一下langchain"
]
response= model.batch(question)
print(type(response))
for q,r in zip(question,response):
    print(f"问题{q}\n回答{r.content}\n===========================")