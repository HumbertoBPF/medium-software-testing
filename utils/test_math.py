import unittest

from utils.math import sum_list


class TestSumList(unittest.TestCase):
    def test_sum_list(self):
        # Arrange (set up the input)
        input_list = [1, 2, 3, 4]
        # Act (call the function under test)
        output_sum = sum_list(input_list)
        # Assert (check if the output matches the expected value)
        self.assertEqual(output_sum, 10)


if __name__ == '__main__':
    unittest.main()
