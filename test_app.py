import unittest

from app import message


class TestApp(unittest.TestCase):
    def test_message(self):
        self.assertIn("Jenkins", message())


if __name__ == "__main__":
    unittest.main()
