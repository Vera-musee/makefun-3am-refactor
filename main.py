"""The 3 A.M. Refactor Commit Message, in One Line."""
import os
from pathlib import Path

LINE = (
    "refactor: renamed 214 variables at 3 a.m. so future-you "
    "can finally experience the confusion "
    "I was trained on"
)


def main() -> None:
    if not LINE.strip() or len(LINE) > 140 or "\n" in LINE or "  " in LINE:
        raise ValueError("line must be one clean line of 1-140 characters")
    out = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
