import json
import sys
import tempfile
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parents[1]))

from DynamoDBConverter import convert_json
from Jsonconvert import xml_to_json


class ConverterTests(unittest.TestCase):
    def test_json_conversion_preserves_input(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "record.json"
            source.write_text('{"name": "Ada", "count": 2}\n', encoding="utf-8")
            output = convert_json(source)
            self.assertEqual(json.loads(source.read_text()), {"name": "Ada", "count": 2})
            self.assertEqual(json.loads(output.read_text())["M"]["count"]["N"], "2")

    def test_xml_conversion_uses_default_output_without_deleting_input(self):
        with tempfile.TemporaryDirectory() as directory:
            source = Path(directory) / "record.xml"
            source.write_text("<record><name>Ada</name></record>", encoding="utf-8")
            output = xml_to_json(source)
            self.assertTrue(source.exists())
            self.assertIn("Ada", output.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
