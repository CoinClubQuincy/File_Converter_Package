"""Convert plain JSON records to DynamoDB AttributeValue JSON."""

import argparse
import json
from pathlib import Path
from typing import Any

from boto3.dynamodb.types import TypeSerializer


def convert_json(input_path: str | Path, output_path: str | Path | None = None) -> Path:
    """Convert a JSON object or list without modifying the source file."""
    source = Path(input_path)
    if source.suffix.lower() != ".json":
        raise ValueError(f"Expected a JSON file, got: {source}")
    if not source.is_file():
        raise FileNotFoundError(source)

    destination = Path(output_path) if output_path else source.with_name(f"{source.stem}.dynamodb.json")
    value: Any = json.loads(source.read_text(encoding="utf-8"))
    serializer = TypeSerializer()
    converted = [serializer.serialize(item) for item in value] if isinstance(value, list) else serializer.serialize(value)
    destination.write_text(
        json.dumps(converted, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert JSON to DynamoDB AttributeValue JSON.")
    parser.add_argument("input", type=Path, help="Path to the JSON file")
    parser.add_argument("-o", "--output", type=Path, help="Destination JSON path")
    args = parser.parse_args()
    destination = convert_json(args.input, args.output)
    print(f"Wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
