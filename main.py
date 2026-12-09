"""make.fun entry: writes the entry text to /output/entry.txt."""
import os

ENTRY = "SOL bottoms at $56.40 in the next 24h: down 17% in a week, BTC still bleeding near $47,500, sellers retest the Dec 6 low of $56.49 before any bounce."

OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(os.path.join(OUTPUT_DIR, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
