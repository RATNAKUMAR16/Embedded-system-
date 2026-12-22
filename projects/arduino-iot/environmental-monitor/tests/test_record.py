import importlib.util
from pathlib import Path
import unittest
p=Path(__file__).resolve().parents[1]/"src"/"record.py"; s=importlib.util.spec_from_file_location("record",p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
class RecordTests(unittest.TestCase):
    def test_record_fields(self): self.assertIn('"temperature_c": 22.5',m.make_record("t",22.5,45))
    def test_invalid_humidity(self):
        with self.assertRaises(ValueError): m.make_record("t",22,101)
    def test_non_finite_temperature(self):
        with self.assertRaises(ValueError): m.make_record("t",float("nan"),45)
if __name__ == "__main__": unittest.main()
