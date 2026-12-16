"""The Printer's Defence: one first-person excuse from the office printer."""

import os

# The printer's defence: weeks of neglect, then an impossible five-minute
# demand. The warm-up punchline lands last, where the timing needs it.
LINE = "You ignore me for weeks, then demand 60 pages in five minutes. Even I need a warm-up."


def main():
    output_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
