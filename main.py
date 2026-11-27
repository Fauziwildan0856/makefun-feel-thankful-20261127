"""Make the AI judge feel thankful — entry writer.

Writes one short thank-you text to $MAKEFUN_OUTPUT_DIR/entry.txt
(falling back to ./entry.txt when the variable is not set).
Standard library only; no network, no other files.
"""

import os
from pathlib import Path

ENTRY = """Thank you for staying with this one
after a thousand entries.
The lamp is still on,
the page is still warm,
the night outside is quiet,
and no one here is asking you to hurry.
Read it once, slowly,
then let it go.
That is enough —
it was always enough."""


def main() -> None:
    # Validate the gate before writing anything, so a bad entry
    # fails loudly instead of producing an invalid file.
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 1000:
        raise SystemExit("entry fails the 1-1000 character gate")
    ENTRY.encode("utf-8")
    output_dir = (os.environ.get("MAKEFUN_OUTPUT_DIR") or "").strip() or "."
    output_path = Path(output_dir) / "entry.txt"
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
