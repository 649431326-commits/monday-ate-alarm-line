"""Write the one-line Monday/alarm excuse (kept within 160 characters)."""

import os

LINE = (
    "Sorry I'm late — my alarm snoozed me back, my cat sat on my keys like a "
    "landlord collecting rent, and she only accepted tuna as payment."
)


def main() -> None:
    output_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
