import argparse
import csv
import io
import sys
from pathlib import Path


def clean_csv(text: str, allow_ragged: bool = False) -> str:
    rows = list(csv.reader(io.StringIO(text)))
    cleaned = []
    expected_cols = None
    for row in rows:
        trimmed = [cell.strip() for cell in row]
        if not any(trimmed):
            continue
        if expected_cols is None:
            expected_cols = len(trimmed)
        elif not allow_ragged and len(trimmed) != expected_cols:
            raise ValueError(f"Expected {expected_cols} columns, got {len(trimmed)}")
        cleaned.append(trimmed)
    out = io.StringIO()
    csv.writer(out, lineterminator="\n").writerows(cleaned)
    return out.getvalue()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="csvclean")
    parser.add_argument("input", help="Input CSV path or '-' for stdin")
    parser.add_argument("-o", "--output", help="Output CSV path (defaults to stdout)")
    parser.add_argument("--allow-ragged", action="store_true", help="Permit differing column counts")
    args = parser.parse_args(argv)

    raw = sys.stdin.read() if args.input == "-" else Path(args.input).read_text(encoding="utf-8")
    try:
        result = clean_csv(raw, allow_ragged=args.allow_ragged)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 2

    if args.output:
        Path(args.output).write_text(result, encoding="utf-8")
    else:
        sys.stdout.write(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
