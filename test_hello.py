"""Tests for hello.py, using only Python's built-in unittest module."""

import unittest

from hello import greet


class TestGreet(unittest.TestCase):
    def test_greets_world(self):
        self.assertEqual(greet("World"), "Hello, World!")

    def test_greets_a_name(self):
        self.assertEqual(greet("Ada"), "Hello, Ada!")

    def test_empty_name(self):
        # An empty name still produces the surrounding greeting text.
        self.assertEqual(greet(""), "Hello, !")


if __name__ == "__main__":
    unittest.main()
