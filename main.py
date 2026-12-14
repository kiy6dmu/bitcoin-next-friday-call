"""Write the one-line Bitcoin call for next Friday to /output/entry.txt."""

import os

ENTRY = (
    "BTC prints $49,260 on Friday, Dec 18: $1.56B of call-heavy options "
    "expire that morning with max pain at $51,000, so dealer hedging "
    "pulls spot up toward it."
)


def check(entry: str) -> str:
    """The gate takes 1 to 160 UTF-8 characters, not only white space."""
    if not entry.strip() or len(entry) > 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(entry)}")
    return entry


def main() -> None:
    check(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
