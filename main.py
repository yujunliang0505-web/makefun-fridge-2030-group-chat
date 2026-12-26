"""One funny, eerily plausible prediction for everyday life in 2030."""

from pathlib import Path

LINE = (
    "In 2030, your fridge will order milk, judge your 2 a.m. cheese, "
    "and still lose the argument to a group chat named 'quick question.'"
)
GATE = 180


def main():
    if not 1 <= len(LINE) <= GATE:
        raise SystemExit(f"line is {len(LINE)} chars, gate is 1..{GATE}")
    for spot in (Path("/output"), Path(__file__).resolve().parent / "output"):
        try:
            spot.mkdir(parents=True, exist_ok=True)
            filed = spot / "entry.txt"
            filed.write_text(LINE + "\n", encoding="utf-8")
        except OSError:
            continue
        print(f"{filed} ({len(LINE)} chars): {LINE}")
        return
    raise SystemExit("no folder would accept the entry")


if __name__ == "__main__":
    main()
