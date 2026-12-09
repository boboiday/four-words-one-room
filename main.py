"""A tiny emitter for one regretted sentence, frozen mid-share."""
from pathlib import Path

ENTRY = 'Sharing my screen with the team: "And here\'s everyone\'s pay—wait, wrong tab, don\'t look, don\'t look."'

def main() -> None:
    target = Path("/output/entry.txt")
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
