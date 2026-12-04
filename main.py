"""Write one original office-life joke to /output/entry.txt."""

from pathlib import Path

JOKE = (
    "Our AI notetaker assigned me three action items from a meeting I missed "
    "and promoted Speaker 2 for approving all three with one 'sounds good'."
)


def main() -> None:
    text = JOKE
    encoded = text.encode("utf-8")
    assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
    assert text.strip(), "entry must not be only whitespace"
    assert encoded.decode("utf-8") == text, "entry must round-trip as UTF-8"

    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text, encoding="utf-8")
    except OSError:
        out = Path("./entry.txt")
        out.write_text(text, encoding="utf-8")

    print(text)
    print(len(text))


if __name__ == "__main__":
    main()
