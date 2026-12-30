import unittest

from components.registers import register_bit


class TestRegisters(unittest.TestCase):

    def test_register_write(self):
        for data in range(2):
            for current in range(2):

                result = register_bit(
                    str(data), str(current), "1"
                )

                self.assertEqual(eval(result), data)

    def test_register_keep_value(self):
        for data in range(2):
            for current in range(2):

                result = register_bit(
                    str(data), str(current), "0"
                )

                self.assertEqual(eval(result), current)


if __name__ == "__main__":
    unittest.main()