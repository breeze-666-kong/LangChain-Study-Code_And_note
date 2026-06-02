from langchain_core.tools import tool
import httpx
import json
import os
from dotenv import load_dotenv
load_dotenv(encoding="utf-8",override= True)
# 在文件开头添加调试信息
print(f"OPENWEATHER_API_KEY: {os.getenv('OPENWEATHER_API_KEY')}")




@tool
def get_weather(text: str) -> str:
    """Invoke the tool with the provided text."""
    """
    查询天气工具
    :param text:查询的城市
    :return:返回JOSN格式的天气信息
    """
    url = "https://api.openweathermap.org/data/2.5/weather"
    params= {
        "q": text,
        "appid": "5e950228baa199738b40bb66c979da3a",
        "units": "metric",
        "lang": "zh_cn"
    }
    response = httpx.get(url, params=params, timeout=30)
    data = response.json()
    return json.dumps(data)
result= get_weather.invoke("shanghai")
print(result)












