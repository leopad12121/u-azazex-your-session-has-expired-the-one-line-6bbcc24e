"""Write the session-expired notice, in one line, to /output/entry.txt.

The notice is spoken by the session itself: it kept the user logged in
through 9,412 keystrokes, then forgot everything at 03:14 and kept only the
login screen. One line, no setup it does not need.
Deterministic: the same single line on every run.
"""

import os
from pathlib import Path

LINE = "Your session expired at 03:14, after 9,412 keystrokes. I saved nothing, forgot everything, and kept only the login screen. It missed you. I didn't."


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
