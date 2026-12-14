"""Write one bathroom-mirror note to the grader's output file."""

from pathlib import Path


NOTE = (
    "You look great — ignore the hair, it's just your brain "
    "trying to escape before coffee. Kettle's on, good mug's yours."
)


def main() -> None:
    if not 1 <= len(NOTE) <= 140:
        raise ValueError(f"note must be 1-140 characters, got {len(NOTE)}")
    if not NOTE.strip():
        raise ValueError("note must not be only whitespace")

    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
