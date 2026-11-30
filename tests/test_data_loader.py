import copy
import json
import os
import tempfile
import unittest

from src.data_loader import DataError, load_modifications, load_vehicles

VALID_MODIFICATION = {
    "id": "tires",
    "name": "Tires",
    "category": "tires",
    "cost": 500,
    "compatible_vehicles": ["car"],
    "ratings": {"acceleration": 1, "handling": 2, "braking": 3},
    "requires": [],
    "reason": "Grip.",
    "hp_gain": {"low": 0, "high": 0},
}


class ShippedDataTests(unittest.TestCase):
    def test_every_modification_fits_only_known_vehicles(self):
        vehicle_ids = {vehicle.id for vehicle in load_vehicles()}
        for mod in load_modifications():
            with self.subTest(mod=mod.id):
                self.assertTrue(vehicle_ids.issuperset(mod.compatible_vehicles))

    def test_ids_are_unique(self):
        for records in (load_vehicles(), load_modifications()):
            ids = [record.id for record in records]
            self.assertEqual(len(ids), len(set(ids)))


class InvalidDataTests(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.path = os.path.join(folder.name, "data.json")

    def write(self, text):
        with open(self.path, "w", encoding="utf-8") as file:
            file.write(text)

    def assert_modification_rejected(self, **changes):
        record = copy.deepcopy(VALID_MODIFICATION)
        record.update(changes)
        self.write(json.dumps([record]))
        with self.assertRaises(DataError):
            load_modifications(self.path)

    def test_missing_file(self):
        with self.assertRaises(DataError):
            load_vehicles(self.path)

    def test_unusable_file_contents(self):
        for text in ("", "{bad json", "{}", "[]", "[1]", '[{"id": "car"}]'):
            with self.subTest(text=text):
                self.write(text)
                with self.assertRaises(DataError):
                    load_vehicles(self.path)

    def test_valid_modification_is_accepted(self):
        self.write(json.dumps([VALID_MODIFICATION]))
        self.assertEqual(load_modifications(self.path)[0].id, "tires")

    def test_invalid_costs(self):
        for cost in ("500", 0, -5, None, True):
            with self.subTest(cost=cost):
                self.assert_modification_rejected(cost=cost)

    def test_invalid_ratings(self):
        for ratings in ({"handling": 1}, {"acceleration": "9", "handling": 1, "braking": 1}, None):
            with self.subTest(ratings=ratings):
                self.assert_modification_rejected(ratings=ratings)

    def test_invalid_horsepower_gains(self):
        for gain in (None, {}, {"low": 10, "high": 5}, {"low": -1, "high": 5}, {"low": "1", "high": 2}):
            with self.subTest(gain=gain):
                self.assert_modification_rejected(hp_gain=gain)

    def test_unknown_requirement(self):
        self.assert_modification_rejected(requires=["missing-part"])


if __name__ == "__main__":
    unittest.main()
