from pathlib import Path

LINE = (
    "refactor: rename x to y in one place (214 files, "
    "+214,000/-213,786) - surgical as planned, have a great weekend!"
)


def main():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    text = LINE + "\n"
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    out.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
