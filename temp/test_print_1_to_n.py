import io
import unittest
from contextlib import redirect_stdout

from print_1_to_n import recursion, recursion_up


def run(fn, *args):
    buf = io.StringIO()
    with redirect_stdout(buf):
        fn(*args)
    return buf.getvalue().split()


CASES = [(5, ["1", "2", "3", "4", "5"]), (3, ["1", "2", "3"]), (1, ["1"]),
         (0, []), (-5, [])]


class TestVersionA(unittest.TestCase):
    def test_cases(self):
        for n, exp in CASES:
            with self.subTest(n=n):
                self.assertEqual(run(recursion, n), exp)

    def test_depth(self):
        # stays within Python's default limit of 1000
        self.assertEqual(run(recursion, 900), [str(i) for i in range(1, 901)])


class TestVersionB(unittest.TestCase):
    def test_cases(self):
        for n, exp in CASES:
            with self.subTest(n=n):
                self.assertEqual(run(recursion_up, 1, n), exp)


if __name__ == "__main__":
    unittest.main(verbosity=2)
