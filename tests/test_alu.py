import unittest

from components.alu import multiplexer


class TestALU(unittest.TestCase):

    def test_multiplexer(self):
        values = ["1", "0", "1", "1", "0", "0"]

        for opcode in range(6):

            formula = multiplexer(
                str(opcode), values
            )

            formula = formula.replace("=", "==")

            self.assertEqual(
                eval(formula), int(values[opcode])
            )


if __name__ == "__main__":
    unittest.main()