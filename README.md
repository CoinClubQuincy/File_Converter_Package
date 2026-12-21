# File Converter Package

Small, dependency-light Python utilities for converting XML and JSON data into formats suitable for AWS DynamoDB workflows.

## Included tools

- `Jsonconvert.py` — convert XML into readable JSON without modifying the source file.
- `DynamoDBConverter.py` — convert ordinary JSON into DynamoDB AttributeValue JSON.
- `tests/test_converters.py` — regression coverage for both converters.

## Quick start

```bash
python3 -m pip install -r requirements.txt

python3 Jsonconvert.py input.xml --output output.json
python3 DynamoDBConverter.py input.json --output dynamodb.json

python3 -m unittest discover -s tests -v
```

If no output path is supplied, each converter writes a sibling file with an appropriate `.json` suffix. Inputs are preserved.

## Scope

This is a focused utility repository, not an AWS deployment framework. The converters do not upload data, create tables, or handle credentials. Review generated output before loading it into a production table.

## License

No license file is currently included. Add a license before distributing a fork.
