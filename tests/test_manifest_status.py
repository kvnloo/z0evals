"""The study-manifest schema must admit the preregistered status (voyager-eureka-curriculum-v0) and still reject junk."""
import json
from pathlib import Path
import unittest

SCHEMA = Path(__file__).resolve().parents[1] / 'schemas' / 'study-manifest.schema.json'


class ManifestStatus(unittest.TestCase):
    def test_status_enum(self):
        enum = json.loads(SCHEMA.read_text())['properties']['status']['enum']
        self.assertEqual(enum, ['draft', 'preregistered', 'frozen', 'published', 'superseded'])
        self.assertNotIn('anything', enum)


if __name__ == '__main__':
    unittest.main()
