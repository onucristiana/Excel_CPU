import unittest

from components.adders import half_adder, full_adder


class TestAdders(unittest.TestCase):

    def test_half_adder(self):
        for a in range(2):
            for b in range(2):

                sum_bit, carry = half_adder(
                    str(a), str(b)
                )

                self.assertEqual(
                    eval(sum_bit), (a + b) % 2
                )

                self.assertEqual(
                    eval(carry), (a + b) // 2
                )

    def test_full_adder(self):
        for a in range(2):
            for b in range(2):
                for c in range(2):

                    sum_bit, carry = full_adder(
                        str(a), str(b), str(c)
                    )

                    total = a + b + c

                    self.assertEqual(
                        eval(sum_bit), total % 2
                    )

                    self.assertEqual(
                        eval(carry), total // 2
                    )


if __name__ == "__main__":
    unittest.main()