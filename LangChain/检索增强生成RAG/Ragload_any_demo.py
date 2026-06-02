from langchain_community.document_loaders import TextLoader
file_url=r"D:\develop\LangChain\检索增强生成RAG\assets\sample.txt"
encoding = "utf-8"

docs= TextLoader(file_url, encoding).load()
print(docs)






