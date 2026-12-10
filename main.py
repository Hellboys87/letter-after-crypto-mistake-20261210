"""Write a short letter for a friend after their first crypto mistake."""

import os
from pathlib import Path

LETTER = (
    "Hey,\n"
    "\n"
    "I know that hollow, sick feeling when you realize the money is "
    "gone and there is no undo button. I have sat there refreshing the "
    "same screen, hoping it would change. It does not make you foolish. "
    "It makes you new, in a place built to rush new people.\n"
    "\n"
    "Here is the lesson I kept: never risk money you need, and never "
    "make a second decision just to win back the first. Pause. Write "
    "down what happened. Let the shame cool before you touch anything "
    "again. Tell someone you trust, too; carrying it alone makes it "
    "heavier than it has to be.\n"
    "\n"
    "You are still here, and that matters more than one bad trade. "
    "Go slower now. Small steps, clear head. I am in your corner.\n"
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LETTER, encoding="utf-8")


if __name__ == "__main__":
    main()
