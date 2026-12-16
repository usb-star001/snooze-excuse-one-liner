import os

# Winner of the pairwise self-judge in notes.md: one exact number (third),
# one concrete prop (blanket), snooze framed as a responsible safety step,
# twist at the end (liftoff). Runner-up was the 9-minute ceasefire line.
LINE = "This third snooze is just a safety inspection of the blanket before liftoff."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
