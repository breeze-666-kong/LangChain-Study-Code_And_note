from openai import OpenAI

model= OpenAI(
    api_key="sk-14fd29f4451449cbb013458844d60fa3",
    base_url="https://dashscope.aliyuncs.com/compatible-mode/v1"
)
response = model.embeddings.create(
    model="text-embedding-v4",
    input="衣服的质量杠杠的"
)
print(response.model_dump_json())