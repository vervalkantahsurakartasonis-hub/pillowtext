from os import environ
from pathlib import Path

OPENING = "You punch me into shape every night and still ask "
PUNCHLINE = "why I'm not as soft as the one you fell for."
TEXT = OPENING + PUNCHLINE


def deliver() -> Path:
    folder = Path(environ.get("OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(TEXT + "\n", encoding="utf-8")
    target.chmod(0o644)
    return target


if __name__ == "__main__":
    deliver()
