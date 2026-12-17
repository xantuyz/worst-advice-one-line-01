import os
import sys
from pathlib import Path

LINE = (
    "'Buy land, they aren't making more of it,' Dad said; "
    "mine is underwater at high tide, and the ducks refuse to pay rent."
)


def output_dir() -> Path:
    if len(sys.argv) > 1 and sys.argv[1]:
        return Path(sys.argv[1])
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        return Path(env_dir)
    return Path("/output")


def check_line(line: str) -> None:
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not 1 <= len(line) <= 140:
        raise ValueError(f"entry length {len(line)} outside 1-140 characters")


def main() -> None:
    check_line(LINE)
    target = output_dir()
    target.mkdir(parents=True, exist_ok=True)
    entry_path = target / "entry.txt"
    expected = (LINE + "\n").encode("utf-8")
    entry_path.write_bytes(expected)
    written = entry_path.read_bytes()
    if written != expected:
        raise RuntimeError("read-back mismatch for entry.txt")
    decoded = written.decode("utf-8").rstrip("\n")
    check_line(decoded)
    if decoded != LINE:
        raise RuntimeError("decoded entry differs from LINE")


if __name__ == "__main__":
    main()
