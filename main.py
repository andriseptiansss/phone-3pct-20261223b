import os
from pathlib import Path

LINE = (
    "3% left. spending my last minute telling you the bedside "
    "charger has been unplugged since tuesday night."
)


def main() -> None:
    if not 1 <= len(LINE) <= 140 or not LINE.strip():
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1-140")
    if "\n" in LINE:
        raise SystemExit("entry has to stay one line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
