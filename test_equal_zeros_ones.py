import unittest
import json
from turing_machine import TuringMachine

class TestEqualZerosOnes(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Load the Turing Machine definition once for all tests."""
        try:
            with open('tm_config_equal.json', 'r') as f:
                config = json.load(f)
            cls.tm = TuringMachine(config)
        except FileNotFoundError:
            raise Exception("Could not find tm_config_equal.json. Make sure it is in the same directory.")

    def test_accept_empty_string(self):
        """Test case for the empty string, which should be accepted."""
        result = self.tm.run("", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_accept_01(self):
        """Test case for '01'."""
        result = self.tm.run("01", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_accept_10(self):
        """Test case for '10'."""
        result = self.tm.run("10", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_accept_0011(self):
        """Test case for '0011'."""
        result = self.tm.run("0011", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_accept_1100(self):
        """Test case for '1100'."""
        result = self.tm.run("1100", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_accept_0101(self):
        """Test case for '0101' (interleaved)."""
        result = self.tm.run("0101", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_accept_1001(self):
        """Test case for '1001' (interleaved)."""
        result = self.tm.run("1001", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_reject_0(self):
        """Test case for '0' (unbalanced)."""
        result = self.tm.run("0", mode='auto')
        self.assertEqual(result, "Rejected")

    def test_reject_1(self):
        """Test case for '1' (unbalanced)."""
        result = self.tm.run("1", mode='auto')
        self.assertEqual(result, "Rejected")

    def test_reject_001(self):
        """Test case for '001' (unbalanced)."""
        result = self.tm.run("001", mode='auto')
        self.assertEqual(result, "Rejected")

    def test_reject_110(self):
        """Test case for '110' (unbalanced)."""
        result = self.tm.run("110", mode='auto')
        self.assertEqual(result, "Rejected")

if __name__ == '__main__':
    unittest.main()
