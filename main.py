"""Write the Hot Take entry to entry.txt."""

import os

TEXT = "My coding agent forgot the auth module it wrote on Tuesday, rewrote it on Wednesday, and on Thursday my teammate merged both."

if not 1 <= len(TEXT) <= 199:
    raise ValueError("entry text must be 1 to 199 characters, got %d" % len(TEXT))


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise ValueError("read-back mismatch: entry.txt does not hold the entry text")


if __name__ == "__main__":
    main()
