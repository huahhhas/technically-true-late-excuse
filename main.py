import os

LINE = (
    "Sorry I'm late: I was held up by a man in my hallway who looks "
    "exactly like me, wouldn't put his shoes on, and then blamed me "
    "for the delay."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
