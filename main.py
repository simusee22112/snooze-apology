import os
from pathlib import Path

LINE = (
    "Please, five more minutes \u2014 in my dream I finally won "
    "an argument, and I have to stay for the apology."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
