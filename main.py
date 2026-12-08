import functools
import json
import os
from pathlib import Path


def load(root: Path) -> str:
    return (root / "entry.txt").read_text(encoding="utf-8").strip()


def gate(text: str) -> str:
    if not 1 <= len(text) <= 280:
        raise SystemExit(f"gate: {len(text)} chars outside 1..280")
    return text


def emit(folder: Path, text: str) -> dict:
    folder.mkdir(parents=True, exist_ok=True)
    dest = folder / "entry.txt"
    dest.write_text(text, encoding="utf-8")
    return {"chars": len(text), "dest": str(dest), "accepted": True}


def main() -> None:
    root = Path(__file__).resolve().parent
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "out")
    steps = [load, gate]
    text = functools.reduce(lambda acc, step: step(acc), steps, root)
    print(json.dumps(emit(folder, text)))


if __name__ == "__main__":
    main()
