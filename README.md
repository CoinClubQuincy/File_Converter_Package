# File Converter Package

> Experimental Python utilities for converting XML and JSON data toward AWS DynamoDB workflows.

This repository contains early scripts for XML-to-JSON conversion and DynamoDB-style JSON serialization, with exploratory hooks for Excel and CSV input.

## Included scripts

- `Jsonconvert.py` — early XML-to-JSON conversion utility.
- `DynamoDBConverter.py` — experimental JSON conversion and future DynamoDB upload wrapper.

## Repository status

This is an archival prototype, not a maintained package. The scripts contain unfinished paths, hard-coded local assumptions, and no automated test suite. Review and refactor before using them with production data or AWS credentials.

## Historical context

The repository records an early stage of cloud-data tooling work: normalizing files, preparing JSON, and eventually loading structured data into DynamoDB.