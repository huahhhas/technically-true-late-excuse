import os

ENTRY = (
    "Sorry I'm late — a man kept me talking at my front door for twenty "
    "minutes and would not take the hint. It was me, rehearsing this "
    "excuse out loud."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
