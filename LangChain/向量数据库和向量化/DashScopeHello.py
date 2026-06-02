import dashscope
from http import HTTPStatus

input_text = "衣服的质量杠杠的"
resp = dashscope.TextEmbedding.call(
    model="text-embedding-v3",
    api_key=""
)

if resp.status_code == HTTPStatus.OK:
    print(resp)