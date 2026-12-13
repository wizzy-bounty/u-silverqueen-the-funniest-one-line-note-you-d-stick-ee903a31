import os
from pathlib import Path

OPENING = "Stop rehearsing arguments in here — the showerhead has taken your side,"
CLOSING = "and frankly, so have I."


def render_note():
    return f"{OPENING} {CLOSING}"


def main():
    target_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(render_note(), encoding="utf-8")


if __name__ == "__main__":
    main()
