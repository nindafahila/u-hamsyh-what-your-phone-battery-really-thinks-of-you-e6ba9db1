import os

LINE = "I'm at 3%: you watched strangers fold laundry while yours sat damp in the machine since Tuesday."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
