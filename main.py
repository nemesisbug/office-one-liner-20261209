"""Office one-liner entry."""

from pathlib import Path

ENTRY = (
    "Our office fridge has a courtroom now: my labeled lasagna was entered "
    "as Exhibit A, and Kevin's defense was that 'DO NOT EAT' looked like a "
    "serving suggestion for one."
)


def main() -> None:
    try:
        Path("/output/entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        fallback = Path("output/entry.txt")
        fallback.parent.mkdir(parents=True, exist_ok=True)
        fallback.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
