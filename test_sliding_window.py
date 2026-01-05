import unittest

from sliding_window import max_sliding_window


class TestMaxSlidingWindow(unittest.TestCase):
    def test_example(self):
        self.assertEqual(
            max_sliding_window([1, 3, -1, -3, 5, 3, 6, 7], 3),
            [3, 3, 5, 5, 6, 7],
        )

    def test_k1(self):
        self.assertEqual(max_sliding_window([4, 2, 12], 1), [4, 2, 12])

    def test_all_negative(self):
        self.assertEqual(max_sliding_window([-1, -3, -2, -5], 2), [-1, -2, -2])

    def test_increasing(self):
        self.assertEqual(max_sliding_window([1, 2, 3, 4, 5], 3), [3, 4, 5])

    def test_decreasing(self):
        self.assertEqual(max_sliding_window([5, 4, 3, 2, 1], 2), [5, 4, 3, 2])

    def test_invalid_k_zero(self):
        with self.assertRaises(ValueError):
            max_sliding_window([1], 0)

    def test_invalid_k_too_large(self):
        with self.assertRaises(ValueError):
            max_sliding_window([1, 2], 3)


if __name__ == "__main__":
    unittest.main(verbosity=2)
