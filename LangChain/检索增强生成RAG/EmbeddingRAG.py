from langchain_community.document_loaders import Docx2txtLoader
from langchain_community.embeddings import DashScopeEmbeddings
from langchain.chat_models import init_chat_model
from langchain_core.prompts import  PromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_text_splitters import CharacterTextSplitter
from langchain_community.vectorstores import Redis
model = init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key="sk-9f31cd1eecca4ac884e7679f0e15d40b",
    base_url="https://api.deepseek.com"
)
prompt_template = """
    请使用以下提供的文本内容来回答问题。仅使用提供的文本信息，
    如果文本中没有相关信息，请回答"抱歉，提供的文本中没有这个信息"。

    文本内容：
    {context}

    问题：{question}

    回答：
    "
"""

prompt= PromptTemplate(
    template=prompt_template,
    input_variables=["context", "question"]
)
embedding= DashScopeEmbeddings(
    model="text-embedding-v3",
    dashscope_api_key="sk-14fd29f4451449cbb013458844d60fa3"
)

doc= Docx2txtLoader(r"D:\develop\LangChain\检索增强生成RAG\alibaba-java.docx").load()

split1= CharacterTextSplitter(chunk_size=1000, chunk_overlap=0, length_function=len)

txet1= split1.split_documents(doc)
print("文档个数",len(txet1))

vector = Redis.from_documents(
    documents=txet1,
    embedding=embedding,
    redis_url="redis://localhost:26379",
    index_name="my_index3")
retriever= vector.as_retriever(search_kwargs={"k": 2})


rag_chain= ({"context": retriever,
            "question": RunnablePassthrough()}|prompt|model)

question = "00000和A0001分别是什么意思"
result = rag_chain.invoke(question)
print("\n问题:", question)
print("\n回答:", result.content)























