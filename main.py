import ctypes
import string
import os
import time

LICNECE = """
Discord Nitro Generator and Checker - 한국어 버전
Copyright (c) 2021 Drillenissen#4268

이 프로그램은 Discord Nitro 코드 생성 및 검증 도구입니다.
사용은 본인 책임이며, 정책 위반 시 불이익은 본인에게 있습니다.
"""

# Render 환경변수 (배포할 때 WEBHOOK_URL 넣으면 자동으로 들어옴)
WEBHOOK_URL = os.environ.get("WEBHOOK_URL", "https://discord.com/api/webhooks/1578499103896113152/AY_YjAbq_jJuIOnNJAiaUCzu7Dy5UgetL8aAdwYRd_rrxGqBKw6QLO4l2MH4QKGeVSfw")

print(LICNECE)
time.sleep(3)
os.system('cls' if os.name == 'nt' else 'clear')

try:
    from discord_webhook import DiscordWebhook
except ImportError:
    input("discord_webhook 모듈이 설치되지 않았습니다.\npy -3 -m pip install discord_webhook 로 설치하세요.\n(웹훅 사용 안 할 거면 무시해도 됩니다.)\nEnter 누르기...")
    WEBHOOK_URL = ""

try:
    import requests
except ImportError:
    input("requests 모듈이 설치되지 않았습니다.\npy -3 -m pip install requests 로 설치하세요.\nEnter 누르기...")
    exit()

try:
    import numpy
except ImportError:
    input("numpy 모듈이 설치되지 않았습니다.\npy -3 -m pip install numpy 로 설치하세요.\nEnter 누르기...")
    exit()

# 인터넷 연결 확인
try:
    response = requests.get("https://github.com")
except requests.exceptions.ConnectionError:
    input("인터넷에 연결되어 있지 않습니다. 확인 후 다시 시도하세요.\nEnter 누르기...")
    exit()

class NitroGen:
    def __init__(self):
        self.fileName = "Nitro Codes.txt"

    def main(self):
        os.system('cls' if os.name == 'nt' else 'clear')

        if os.name == "nt":
            ctypes.windll.kernel32.SetConsoleTitleW("Nitro Generator and Checker - 한국어 버전")
        else:
            print(f'\33]0;Nitro Generator and Checker - 한국어 버전\a', end='', flush=True)

        print(""" █████╗ ███╗   ██╗ ██████╗ ███╗   ██╗██╗██╗  ██╗
██╔══██╗████╗  ██║██╔═══██╗████╗  ██║██║╚██╗██╔╝
███████║██╔██╗ ██║██║   ██║██╔██╗ ██║██║ ╚███╔╝
██╔══██║██║╚██╗██║██║   ██║██║╚██╗██║██║ ██╔██╗
██║  ██║██║ ╚████║╚██████╔╝██║ ╚████║██║██╔╝ ██╗
╚═╝  ╚═╝╚═╝  ╚═══╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝╚═╝  ╚═╝
""")
        time.sleep(2)
        self.slowType("만든 사람: Drillenissen#4268 && Benz#7274", .02)
        time.sleep(1)

        self.slowType("\n생성할 코드 개수를 입력하세요: ", .02, newLine=False)
        try:
            num = int(input(''))
        except ValueError:
            input("숫자가 아닙니다.\nEnter 누르기...")
            exit()

        if WEBHOOK_URL:
            DiscordWebhook(url=WEBHOOK_URL, content="```시작 중... 유효한 코드가 발견되면 웹훅으로 전송됩니다```").execute()

        valid = []
        invalid = 0
        chars = list(string.ascii_letters + string.digits)

        c = numpy.random.choice(chars, size=[num, 16])
        for s in c:
            try:
                code = ''.join(x for x in s)
                url = f"https://discord.gift/{code}"
                result = self.quickChecker(url, WEBHOOK_URL)

                if result:
                    valid.append(url)
                else:
                    invalid += 1
            except KeyboardInterrupt:
                print("\n사용자가 중단했습니다.")
                break
            except Exception as e:
                print(f"오류 발생 | {url}")

            if os.name == "nt":
                ctypes.windll.kernel32.SetConsoleTitleW(f"Nitro Generator and Checker - 유효: {len(valid)} | 무효: {invalid} - 한국어 버전")
            else:
                print(f'\33]0;Nitro Generator and Checker - 유효: {len(valid)} | 무효: {invalid} - 한국어 버전\a', end='', flush=True)

        print(f"""
결과:
유효: {len(valid)}
무효: {invalid}
유효한 코드: {', '.join(valid)}
""")
        input("\n종료! 5번 Enter 눌러서 프로그램 닫기...")
        [input(i) for i in range(4, 0, -1)]

    def slowType(self, text: str, speed: float, newLine=True):
        for i in text:
            print(i, end="", flush=True)
            time.sleep(speed)
        if newLine:
            print()

    def quickChecker(self, nitro: str, notify=None):
        url = f"https://discordapp.com/api/v9/entitlements/gift-codes/{nitro}?with_application=false&with_subscription_plan=true"
        response = requests.get(url)

        if response.status_code == 200:
            print(f" 유효 | {nitro} ", flush=True, end="" if os.name == 'nt' else "\n")
            with open("Nitro Codes.txt", "w") as file:
                file.write(nitro)

            if notify is not None:
                DiscordWebhook(url=notify, content=f"유효한 Nitro 코드 발견! @everyone\n{nitro}").execute()

            return True
        else:
            print(f" 무효 | {nitro} ", flush=True, end="" if os.name == 'nt' else "\n")
            return False


if __name__ == '__main__':
    Gen = NitroGen()
    Gen.main()
