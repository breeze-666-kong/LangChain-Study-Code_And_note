from langchain_ollama import ChatOllama
model= ChatOllama(base_url="http://127.0.0.1:11434", model="qwen:4b",reasoning= False)
print(model.invoke("你能干什么").content)