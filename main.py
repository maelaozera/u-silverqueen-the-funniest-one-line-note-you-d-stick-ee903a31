import os


NOTE = (
    "Morning. Yes, that's your face. "
    "No, it's not that bad — I married it on purpose."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(NOTE + "\n")


if __name__ == "__main__":
    main()
