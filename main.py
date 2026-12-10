import os

TEXT = (
    "By 2027, Bitcoin is the savings account and AI is the employee: "
    "one never sleeps, the other never stops negotiating a raise in compute."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
