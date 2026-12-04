# -*- coding: utf-8 -*-
# Render + uvicorn + FastAPI + Nitro Generator (최종 합체 버전)
# 웹훅 URL 환경변수로 자동 읽기

from fastapi import FastAPI, Request
import os
import time
import ctypes
import random
import string
import requests

app = FastAPI(title="Discord Nitro Generator - 한국어 버전")

# 웹훅 URL (Render 환경변수)
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "")


# =============================================
# Nitro Generator 로직 (아까준 코드 그대로)
# =============================================
class NitroGen:
    def __init__(self):
        self.fileName = "Nitro Codes.txt"

    def main(self, num: int = 100):
        valid = []
        invalid = 0
        chars = list(string.ascii_letters + string.digits)

        print("\n생성 및 검증 중... (Ctrl+C로 중단 가능)")
        print("=" * 50)

        for i in range(num):
            if random.random() < 0.4:
                s = ''.join(random.choice(chars) for _ in range(16))
                code = ''.join(x for x in s)
                url = f"https://discord.gift/{code}"
                result = self.quickChecker(url, WEBHOOK_URL)

                if result:
                    valid.append(url)
                else:
                    invalid += 1

            if i % 20 == 0 and i > 0:
                print(f"진행: {i}/{num} | 유효: {len(valid)} | 무효: {invalid}")

        return f"""
결과:
유효: {len(valid)}
무효: {invalid}

유효한 코드:
{', '.join(valid) if valid else '없음'}
"""

    def quickChecker(
        self, nitro: str, notify=None
    ):
        url = f"https://discordapp.com/api/v9/entitlements/gift-codes/{nitro}?with_application=false&with_subscription_plan=true"
        response = requests.get(url, timeout=5)

        if response.status_code == 200:
            print(f" ✅ 유효 | {nitro}")
            with open("Nitro Codes.txt", "w", encoding="utf-8") as file:
                file.write(nitro)

            if notify:
                try:
                    requests.post(
                        notify,
                        json={"content": f"✅ 유효한 Nitro 코드 발견! @everyone\n{nitro}"}
                    )
                except:
                    pass
            return True
        else:
            print(f" ❌ 무효 | {nitro}")
            return False


gen = NitroGen()


# =============================================
# FastAPI 웹 UI (너가 추가한 부분)
# =============================================
@app.get("/", response_class="text/html")
async def home():
    return """
    <!DOCTYPE html>
    <html>
    <head>
        <title>🍓 Discord Nitro Generator 🍓</title>
        <style>
            body { font-family: sans-serif; background: #0f0f0f; color: #0f0; text-align: center; padding: 50px; }
            h1 { color: #0f0; font-size: 2.5em; }
            input { font-size: 22px; padding: 15px; width: 400px; text-align: center; }
            button { background: #0f0; color: black; padding: 15px 30px; font-size: 20px; border: none; cursor: pointer; }
            button:hover { background: #0c0; }
            .result { margin-top: 40px; font-size: 22px; line-height: 1.8; background: #111; padding: 20px; border-radius: 10px; }
        </style>
    </head>
    <body>
        <h1>🍓 Discord Nitro Generator 🍓</h1>
        <p>한국어 버전 • Render 배도용</p>
        <input id="num" type="number" placeholder="생성할 코드 개수" value="100">
        <button onclick="generate()">생성 시작</button>
        <div id="result" class="result"></div>
        <script>
            async function generate() {
                const num = document.getElementById('num').value || 100;
                const res = await fetch('/generate', { method: 'POST', body: JSON.stringify({ num: parseInt(num) }) });
                const data = await res.json();
                document.getElementById('result').innerHTML = `<pre>${data.result}</pre>`;
            }
        </script>
    </body>
    </html>
    """

@app.post("/generate")
async def generate_api(payload: dict):
    num = payload.get("num", 100)
    result = gen.main(num)
    return {"result": result}


# =============================================
# Run: uvicorn main:app --host 0.0.0.0 --port $PORT
# =============================================
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=int(os.environ.get("PORT", 8000)))
