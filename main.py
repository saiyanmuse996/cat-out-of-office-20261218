"""Cat's out-of-office auto-reply: one entry, written verbatim for the blind judge."""

import os

ENTRY = "Auto-reply from the cat: my human is on vacation, I am asleep on their keyboard, and your email has been sat on — consider it handled, pending treats."

assert 1 <= len(ENTRY) <= 200, len(ENTRY)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = "output/entry.txt"
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(ENTRY + "\n")
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
