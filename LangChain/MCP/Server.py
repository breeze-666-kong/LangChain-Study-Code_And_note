import httpx
import json
from mcp.server import FastMCP
from loguru import logger
mcp= FastMCP(name="WeatherServerSSE",host="0.0.0.0",port=8080)


@mcp.tool()
def get_weather(city: str) -> str:
    """
    获取天气信息
    """
    url = "https://api.openweathermap.org/data/2.5/weather"
    params = {
        "q": city,
        "appid": "5e950228baa199738b40bb66c979da3a",
        "units": "metric",
        "lang": "zh_cn"
    }
    response = httpx.get(url, params=params, timeout=30)
    data = response.json()
    logger.info(f"查询{city}天气,{data}")
    return json.dumps(data, ensure_ascii=False)


if __name__ == "__main__":
    mcp.run(transport="sse")