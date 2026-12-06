"""Write one Bitcoin price call for 00:00 UTC on 8 December 2026 to /output/entry.txt
(falling back in order to local output/entry.txt and /tmp/entry.txt).
"""

from pathlib import Path

# Entry text must stay within 1-280 characters.
ENTRY_TEXT = (
    "Bitcoin trades at $41,900 at 00:00 UTC on 8 December 2026. "
    "After the 4\u20135 December flush from $59,600 to a $40,800 low forced "
    "a $25M Trump Media margin call, spot ETF outflows keep sellers in control "
    "and price retests the $40,800\u2013$42,000 zone, settling just above it."
)


def write_entry(text: str) -> Path:
    """Write the entry text to the first writable output path."""
    repo_dir = Path(__file__).resolve().parent
    candidates = [
        (Path("/output/entry.txt"), False),
        (repo_dir / "output" / "entry.txt", True),
        (Path("/tmp/entry.txt"), False),
    ]
    last_error: OSError | None = None
    for path, create_parent in candidates:
        try:
            if create_parent:
                path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text(text, encoding="utf-8")
            return path
        except OSError as exc:
            last_error = exc
    raise RuntimeError(f"Failed to write entry text to any candidate path: {last_error}")


def main() -> None:
    assert 1 <= len(ENTRY_TEXT) <= 280, "entry must be 1-280 chars"
    write_entry(ENTRY_TEXT)
    print(len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
