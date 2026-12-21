from pathlib import Path

OPENING_LINE = "2 a.m. again."
GRUMBLE_BODY = (
    "He opens me, stares like I owe him money, "
    "then eats the cheese I was saving for a better life."
)
ENTRY_TEXT = " ".join((OPENING_LINE, GRUMBLE_BODY))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY_TEXT.encode("utf-8"))


if __name__ == "__main__":
    main()
