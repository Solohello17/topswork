"""Tests for the Fruit Store. Run: python -m unittest -v"""

import os
import tempfile
import unittest
from unittest.mock import patch

from controller import customer, fruit_manager, storage, validation


class FruitStoreTest(unittest.TestCase):

    def setUp(self):
        # Use a temporary file so that real data is not changed
        self.folder = tempfile.TemporaryDirectory()
        path = os.path.join(self.folder.name, "test_data.json")
        self.data_file = patch.object(storage, "DATA_FILE", path)
        self.data_file.start()
        self.output = patch("builtins.print")
        self.output.start()

    def tearDown(self):
        self.output.stop()
        self.data_file.stop()
        self.folder.cleanup()

    def run_with_inputs(self, function, *values):
        with patch("builtins.input", side_effect=values):
            return function()

    def add_apple(self):
        self.run_with_inputs(fruit_manager.add_stock, "apple", "5", "100")

    def test_add_stock(self):
        self.add_apple()
        stock = storage.load_data()["stock"]
        self.assertEqual(stock["Apple"], {"qty": 5.0, "price": 100.0})

    def test_duplicate_fruit_is_not_replaced(self):
        self.add_apple()
        self.run_with_inputs(fruit_manager.add_stock, "APPLE")
        self.assertEqual(storage.load_data()["stock"]["Apple"]["qty"], 5.0)

    def test_update_stock(self):
        self.add_apple()
        self.run_with_inputs(fruit_manager.update_stock, "apple", "2", "120")
        stock = storage.load_data()["stock"]
        self.assertEqual(stock["Apple"], {"qty": 2.0, "price": 120.0})

    def test_buy_reduces_stock_and_is_recorded(self):
        self.add_apple()
        self.run_with_inputs(customer.buy_fruit, "apple", "1.5")
        data = storage.load_data()
        self.assertEqual(data["stock"]["Apple"]["qty"], 3.5)
        self.assertEqual(data["transactions"]["2"]["action"], "BUY")

    def test_cannot_buy_more_than_stock(self):
        self.add_apple()
        self.run_with_inputs(customer.buy_fruit, "apple", "6")
        self.assertEqual(storage.load_data()["stock"]["Apple"]["qty"], 5.0)

    def test_invalid_numbers_are_asked_again(self):
        values = ["abc", "-2", "0", "nan", "", "2.5"]
        with patch("builtins.input", side_effect=values):
            self.assertEqual(validation.get_number("qty"), 2.5)

    def test_invalid_names_are_asked_again(self):
        with patch("builtins.input", side_effect=["12", "", " green  apple "]):
            self.assertEqual(validation.get_fruit_name("name"), "Green Apple")

    def test_damaged_file_is_backed_up(self):
        with open(storage.DATA_FILE, "w", encoding="utf-8") as file:
            file.write("not json")
        self.assertEqual(storage.load_data()["stock"], {})
        self.assertTrue(os.path.exists(storage.DATA_FILE + ".bak"))


if __name__ == "__main__":
    unittest.main()
