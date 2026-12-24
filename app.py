from datetime import datetime

VERSION = "v2.0"
MESSAGE = "Hello CI/CD! 这是第 2 个版本（已自动更新）。"


def add(a, b):
    return a + b


def multiply(a, b):
    return a * b


def main():
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    text = (
        f"版本: {VERSION}\n"
        f"信息: {MESSAGE}\n"
        f"计算 2 + 3 = {add(2, 3)}\n"
        f"新增计算 4 * 5 = {multiply(4, 5)}\n"
        f"运行时间: {now}\n"
    )
    print(text)
    with open("output.txt", "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()