import os

ENTRY = (
    "2027: Bitcoin guards the savings, AI does the chores, "
    "and humans get promoted to the only job left: deciding what matters."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
