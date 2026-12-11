"""Write the dying laptop's one-line last words to entry.txt."""

import os

LINE = "1% left: tell my phone at 84% I hope she's happy; she already moved on."


def main() -> None:
    # Competition gate: UTF-8 text of 1 to 120 characters.
    assert 1 <= len(LINE) <= 120
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
