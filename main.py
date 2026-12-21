import os

LINE = "Ho ho ho, sorry I'm late — your chimney wanted two-factor authentication, and Mrs. Claus had my phone."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
