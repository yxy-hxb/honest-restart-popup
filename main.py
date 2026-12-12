"""Write the honest restart notification to the make.fun output directory."""

import os
from pathlib import Path


LINE = "Restart required to install updates. We'll reopen all 40 tabs. Your grant application, due in 60 seconds, will be blank. We've expedited your rejection."


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8", newline="")


if __name__ == "__main__":
    main()
