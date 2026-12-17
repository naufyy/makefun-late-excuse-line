import os

ENTRY = (
    "I got on the right train, fell asleep, and woke up three stops past work "
    "holding a stranger's umbrella like a trophy I now had to return."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
