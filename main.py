import os
from pathlib import Path

NOTE = (
    "Stop rehearsing arguments in here — the showerhead has taken "
    "your side, and frankly, so have I."
)


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(NOTE, encoding="utf-8")


if __name__ == "__main__":
    main()
