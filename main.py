# Toddler negotiation - one bargaining line, written to /output/entry.txt
import os

LINE = (
    "Okay, I eat two peas, you read three stories, and teddy sleeps "
    "first so I can check he's not faking."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
