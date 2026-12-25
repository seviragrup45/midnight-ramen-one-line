"""Write the midnight-ramen-one-line competition entry to /output/entry.txt."""

from __future__ import annotations

import argparse
from pathlib import Path
import sys

DEFAULT_OUTPUT = Path("/output/entry.txt")
MAX_CHARS = 200

RECIPE = (
    "Sear 2 tbsp miso in 1 tbsp butter 60s till blistered; "
    "simmer 10m with 500ml chicken stock, 1 tbsp soy, 3 ginger slices, 2 garlic cloves; "
    "pour over 90s drained ramen, 6-min egg, corn, scallion, nori."
)


def build_payload(recipe: str) -> str:
    """Return the normalized single-line entry payload ending with one LF newline."""
    cleaned = recipe.strip()
    if not cleaned:
        raise ValueError("Recipe entry must not be empty.")
    if "\n" in cleaned or "\r" in cleaned:
        raise ValueError("Recipe entry must be a single line.")
    payload = f"{cleaned}\n"
    if not (1 <= len(payload) <= MAX_CHARS):
        raise ValueError(
            f"Entry length {len(payload)} is outside the allowed 1-{MAX_CHARS} character range."
        )
    # Confirm clean UTF-8 encoding without surrogates.
    payload.encode("utf-8")
    return payload


def write_entry(output_path: Path, payload: str) -> None:
    """Create parent directories if needed and write the UTF-8 payload using LF."""
    output_path.parent.mkdir(parents=True, exist_ok=True)
    with output_path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(payload)


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Write the one-line ramen recipe entry to disk."
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT,
        help="Destination file path (default: /output/entry.txt).",
    )
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    payload = build_payload(RECIPE)
    write_entry(args.output, payload)
    print(f"Wrote {len(payload)} UTF-8 characters to {args.output}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
