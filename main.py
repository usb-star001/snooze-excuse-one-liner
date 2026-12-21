"""Writes the snooze excuse line to /output/entry.txt."""

LINE = (
    "Please, don't ring yet — my partner just said 'fine, you were right "
    "about the thermostat' in her sleep, and five more minutes might get "
    "a repeat before she denies it under oath."
)


def main():
    import os

    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
