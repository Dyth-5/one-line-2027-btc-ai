import os

TEXT = (
    "By the end of 2027, AI agents will hold and spend small Bitcoin "
    "balances on their own — and one will refuse a trade its human "
    "begged it for."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
