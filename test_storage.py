
import unittest
import tempfile
import json
from pathlib import Path
from unittest.mock import patch

import storage


class TestStorage(unittest.TestCase):

    def setUp(self):
        self.temp_dir = tempfile.TemporaryDirectory()
        self.test_file = Path(self.temp_dir.name) / "test_habits.json"

        self.storage_patch = patch.object(
            storage, "DATA_FILE", self.test_file
        )
        self.storage_patch.start()

    def tearDown(self):
        self.storage_patch.stop()
        self.temp_dir.cleanup()

    def test_load_missing_file(self):
        data = storage.load_data()
        self.assertEqual(data, {"habits": []})

    def test_save_and_load_data(self):
        sample_data = {
            "habits": [
                {
                    "id": 1,
                    "name": "Reading",
                    "frequency": "daily",
                    "check_ins": []
                }
            ]
        }

        storage.save_data(sample_data)
        loaded_data = storage.load_data()

        self.assertEqual(loaded_data, sample_data)

    def test_json_file_is_created(self):
        storage.save_data({"habits": []})
        self.assertTrue(self.test_file.exists())

    def test_invalid_json_detection(self):
        self.test_file.write_text(
            "{invalid json}",
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):
            storage.load_data()

    def test_invalid_structure_detection(self):
        invalid_data = {"records": []}

        self.test_file.write_text(
            json.dumps(invalid_data),
            encoding="utf-8"
        )

        with self.assertRaises(ValueError):
            storage.load_data()

    def test_save_rejects_invalid_structure(self):
        with self.assertRaises(ValueError):
            storage.save_data({"records": []})

    def test_unicode_data_preserved(self):
        sample_data = {
            "habits": [
                {
                    "id": 1,
                    "name": "पढ़ना",
                    "frequency": "daily",
                    "check_ins": []
                }
            ]
        }

        storage.save_data(sample_data)
        loaded_data = storage.load_data()

        self.assertEqual(
            loaded_data["habits"][0]["name"],
            "पढ़ना"
        )


if __name__ == "__main__":
    unittest.main()
