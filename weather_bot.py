import requests
import os

# 从环境变量读取密钥
HEFENG_KEY = os.getenv("HEFENG_KEY")
WXPUSHER_APP_TOKEN = os.getenv("WXPUSHER_APP_TOKEN")
WXPUSHER_UID = os.getenv("WXPUSHER_UID")

def check_weather():
    # 1. 查询惠州未来7天天气 (101280301 是惠州代码)
    url = f"https://devapi.qweather.com/v7/weather/7d?location=101280301&key={HEFENG_KEY}"
    res = requests.get(url).json()
    
    if res.get("code") != "200":
        print("获取天气失败")
        return

    # 2. 筛选有雨的日子
    rain_days = []
    for day in res["daily"]:
        # textDay 或 textNight 包含 "雨"
        if "雨" in day["textDay"] or "雨" in day["textNight"]:
            rain_days.append(f"{day['fxDate']}: {day['textDay']} ({day['tempMin']}~{day['tempMax']}°C)")

    # 3. 如果有雨，推送微信
    if rain_days:
        content = "🌧️ 惠州未来7天有雨提醒：\n\n" + "\n".join(rain_days)
        send_wx(content)

def send_wx(content):
    url = "https://wxpusher.zjiecode.com/api/send/message"
    data = {
        "appToken": WXPUSHER_APP_TOKEN,
        "content": content,
        "contentType": 1,
        "uids": [WXPUSHER_UID]
    }
    requests.post(url, json=data)

if __name__ == "__main__":
    check_weather()
