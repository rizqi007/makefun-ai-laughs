"""Write one short, original joke about everyday life with an AI assistant."""

from pathlib import Path


ENTRY = (
    "My AI assistant remembers everything I tell it, except how often "
    "I ask it to remember things for me."
)


def main() -> None:
    output_path = Path("/output/entry.txt")

    try:
        output_path.parent.mkdir(parents=True, exist_ok=True)
        output_path.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        pass

    print(ENTRY)


if __name__ == "__main__":
    main()
