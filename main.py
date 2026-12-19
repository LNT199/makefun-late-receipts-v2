import os

ENTRY = """Late, With Receipts sends proof, not promises: one tap turns your real delay into a boss-ready text with a live ETA and the receipt attached — stalled-train status, GPS pin, or bakery timestamp.
• Pick what happened, choose sheepish or shameless
• Believability slider: plausible to preposterous
• Never repeats an excuse to the same manager
Try: “My GPS sent me through a farmers market; sourdough attached as evidence.”
Download it and arrive late like you planned it."""


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
