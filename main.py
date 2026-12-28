import os

ENTRY = "'Hit the Road Jack' — 986 plays since Priya's boyfriend moved in 'for two weeks'; nine months, one couch, zero rent."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
