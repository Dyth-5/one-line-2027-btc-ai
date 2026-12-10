import os

ENTRY = (
    "By 2027 Bitcoin will be the vault, AI the staff, "
    "and the scarcest asset will be a human who still knows what to want."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
