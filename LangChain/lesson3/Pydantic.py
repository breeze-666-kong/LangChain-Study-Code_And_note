import os
from langchain_classic.chat_models import init_chat_model
from dotenv import load_dotenv
from langchain_core.prompts import ChatPromptTemplate
from pydantic import BaseModel,Field,field_validator
from langchain_core.output_parsers import PydanticOutputParser
from loguru import logger


load_dotenv(encoding='utf-8',override=True)

model = init_chat_model(
    model="deepseek-v4-pro",
    model_provider="openai",
    api_key=os.getenv("DEEPSEEK_API_KEY"),
    base_url="https://api.deepseek.com",
    temperature=2.0
)
class Product(BaseModel):
    name: str = Field(description="产品名称")
    price: int = Field(description="产品价格")
    description: str = Field(description="产品描述")
    @field_validator("description")
    def validate_description(cls, value):
        if len(value) < 10:
            raise ValueError("描述长度不能小于10")
        return value
parser=PydanticOutputParser(pydantic_object=Product)
format_instruction= parser.get_format_instructions()
prompt_template = ChatPromptTemplate.from_messages([
    ("system", "你是一个AI助手，你只能输出结构化的json数据\n{format_instructions}"),
    ("human", "请你输出标题为：{topic}的新闻内容")
])
prompt= prompt_template.format(topic="中国新闻",format_instructions=format_instruction)

result= model.invoke(prompt)
response = parser.invoke(result)
# 记录模型返回的结果
logger.info(f"模型原始输出:\n{result.content}")

# 使用解析器将模型结果解析为Product对象


# 打印解析后的结构化结果
logger.info(f"解析后的结构化结果:\n{response}")

# 打印类型
logger.info(f"结果类型: {type(response)}")

