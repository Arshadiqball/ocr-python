# OCR in Python

A tiny OCR for a bitmap font. A row of # pixels is a mark, and a blank row separates characters.

People look this up as `ocr github python` when they want source code they can run, read, and change.

## Features

- Characters are separated by an empty column.
- A full column is the letter I.
- An empty picture is rejected.
- The result is the text you read.

## Quick start

```bash
python ocr_python.py
python test_ocr_python.py
```

## Example

```python
from ocr_python import read
print(read(["#.", ".#"]))
```

## How it fits together

Pass a grid of rows made of # and dots. read() returns the text. Use Tesseract when the page is a photo.

## Limits

This font only contains the letter I and a space, which is enough to prove the column reader.

Python 3.11 or newer. The standard library is the only dependency. This repo does not contain API keys.

## License

MIT
