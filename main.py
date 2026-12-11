import os
from pathlib import Path


EXCUSE = (
    "because my laptop restarts invoice-worker every time I hit Save; "
    "at 3:12 a.m. Priya learned our memory-leak fix was just me correcting typos."
)


def main() -> None:
    os.umask(0o022)
    entry_path = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output") + "/entry.txt")
    entry_path.parent.mkdir(parents=True, exist_ok=True)
    with entry_path.open("w", encoding="utf-8", newline="\n") as entry_file:
        entry_file.write(EXCUSE + "\n")
    entry_path.chmod(0o644)


if __name__ == "__main__":
    main()
