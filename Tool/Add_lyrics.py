import argparse
import sys
from pathlib import Path


def Add(path: Path, prefix: str = "- ", keep_empty: bool = False):
    if not path.exists():
        sys.exit(f"❌ File doesn't exist:{path}")

    with path.open("r", encoding="utf-8") as f:
        lines = f.read().splitlines()

    out_lines = []
    for line in lines:
        if not keep_empty and not line.strip():
            continue
        out_lines.append(f"{prefix}{line}")

    path.write_text("\n".join(out_lines) + "\n", encoding="utf-8")
    print(f"✅ Updated in place: {path} (total {len(out_lines)} lines)")


def main():
    parser = argparse.ArgumentParser(
        description="Add '- ' before each sentence in the file (replace in place)"
    )
    parser.add_argument("input", help="Enter the file path")
    parser.add_argument("-p", "--prefix", default="- ", help="Prefix, default '- '")
    parser.add_argument("--keep-empty", action="store_true", help="Keep blank lines")
    args = parser.parse_args()

    Add(Path(args.input), args.prefix, args.keep_empty)


if __name__ == "__main__":
    main()
