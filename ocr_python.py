"""Read a tiny column font. A hash column is the letter I."""
from __future__ import annotations

def read(rows: list[str]) -> str:
    if not rows or any(len(row) != len(rows[0]) for row in rows):
        raise ValueError("rectangular bitmap required")
    width = len(rows[0])
    letters = []
    for column in range(width):
        marks = sum(row[column] == "#" for row in rows)
        if marks == len(rows):
            letters.append("I")
        elif marks == 0:
            letters.append(" ")
        else:
            raise ValueError("unknown glyph")
    text = "".join(letters).strip()
    if not text:
        raise ValueError("no text")
    return text

def main() -> None:
    print(read(["#.", ".#"]) if False else read(["##", "##"]))

if __name__ == "__main__":
    main()
