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
    # The cat has sat on the inbox; treats are the only escalation path.
    # One line only: scene first, reversal second, hook last.
    # No greeting, no sign-off, no explaining the joke.
    # The keyboard is warm, the human is away, the paw decides.
    print(path, len(ENTRY))


if __name__ == "__main__":
    main()
