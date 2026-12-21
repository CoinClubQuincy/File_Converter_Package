"""Convert an XML document to JSON without modifying the source file."""

import argparse
import json
from pathlib import Path
from xml.etree.ElementTree import fromstring

from xmljson import yahoo


def xml_to_json(input_path: str | Path, output_path: str | Path | None = None) -> Path:
    """Convert *input_path* and return the path written to disk."""
    source = Path(input_path)
    if source.suffix.lower() != ".xml":
        raise ValueError(f"Expected an XML file, got: {source}")
    if not source.is_file():
        raise FileNotFoundError(source)

    destination = Path(output_path) if output_path else source.with_suffix(".json")
    document = yahoo.data(fromstring(source.read_text(encoding="utf-8")))
    destination.write_text(
        json.dumps(document, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return destination


def main() -> int:
    parser = argparse.ArgumentParser(description="Convert an XML file to JSON.")
    parser.add_argument("input", type=Path, help="Path to the XML file")
    parser.add_argument("-o", "--output", type=Path, help="Destination JSON path")
    args = parser.parse_args()
    destination = xml_to_json(args.input, args.output)
    print(f"Wrote {destination}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
