import unittest
import json
from turing_machine import TuringMachine

class TestTuringMachine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        """Load the Turing Machine definition once for all tests."""
        try:
            with open('tm_config.json', 'r') as f:
                config = json.load(f)
            cls.tm = TuringMachine(config)
        except FileNotFoundError:
            raise Exception("Could not find tm_config.json. Make sure it is in the same directory.")

    def test_accept_empty_string(self):
        """Test case for the empty string (n=0), which should be accepted."""
        result = self.tm.run("", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_accept_01(self):
        """Test case for '01' (n=1)."""
        result = self.tm.run("01", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_accept_0011(self):
        """Test case for '0011' (n=2)."""
        result = self.tm.run("0011", mode='auto')
        self.assertEqual(result, "Accepted")

    def test_reject_001(self):
        """Test case for '001' (unbalanced), should be rejected."""
        result = self.tm.run("001", mode='auto')
        self.assertEqual(result, "Rejected")

    def test_reject_1100(self):
        """Test case for '1100' (wrong order), should be rejected."""
        result = self.tm.run("1100", mode='auto')
        self.assertEqual(result, "Rejected")

    def test_reject_0101(self):
        """Test case for '0101' (interleaved), should be rejected."""
        result = self.tm.run("0101", mode='auto')
        self.assertEqual(result, "Rejected")

    def test_reject_unbalanced_1(self):
        """Test case for '011' (unbalanced), should be rejected."""
        result = self.tm.run("011", mode='auto')
        self.assertEqual(result, "Rejected")

if __name__ == '__main__':
    unittest.main()
