import unittest

from components.logic_gates import (
    not_gate,
    and_gate,
    or_gate,
    xor_gate,
    nand_gate
)


class TestLogicGates(unittest.TestCase):

    def test_not_gate(self):
        for a in range(2):
            self.assertEqual(
                eval(not_gate(str(a))), 1 - a
            )

    def test_and_gate(self):
        for a in range(2):
            for b in range(2):
                self.assertEqual(
                    eval(and_gate(str(a), str(b))),
                    a & b
                )

    def test_or_gate(self):
        for a in range(2):
            for b in range(2):
                self.assertEqual(
                    eval(or_gate(str(a), str(b))),
                    a | b
                )

    def test_xor_gate(self):
        for a in range(2):
            for b in range(2):
                self.assertEqual(
                    eval(xor_gate(str(a), str(b))),
                    a ^ b
                )

    def test_nand_gate(self):
        for a in range(2):
            for b in range(2):
                self.assertEqual(
                    eval(nand_gate(str(a), str(b))),
                    1 - (a & b)
                )


if __name__ == "__main__":
    unittest.main()