import importlib.util, io, contextlib, itertools, unittest
spec = importlib.util.spec_from_file_location("comb", "/home/sabari/Desktop/dsa/M1/05_combinations.py")
comb = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(comb)
f = comb.combine

def expected(n, k):
    return sorted(list(c) for c in itertools.combinations(range(1, n + 1), k))

def norm(res):
    return sorted(sorted(c) for c in res)

class T(unittest.TestCase):
    def test_example_4_2(self): self.assertEqual(norm(f(4, 2)), expected(4, 2))
    def test_example_1_1(self): self.assertEqual(norm(f(1, 1)), [[1]])
    def test_k_equals_n(self): self.assertEqual(norm(f(4, 4)), [[1, 2, 3, 4]])
    def test_k_is_1(self): self.assertEqual(norm(f(5, 1)), [[1], [2], [3], [4], [5]])
    def test_4_3(self): self.assertEqual(norm(f(4, 3)), expected(4, 3))
    def test_no_reordered_duplicates(self):
        res = f(5, 3)
        self.assertEqual(len(res), len({tuple(sorted(c)) for c in res}))
        self.assertEqual(len(res), 10)
    def test_no_repeated_numbers(self):
        self.assertTrue(all(len(set(c)) == len(c) for c in f(6, 3)))
    def test_results_are_lists(self):
        self.assertTrue(all(isinstance(c, list) for c in f(3, 2)))
    def test_large_count(self): self.assertEqual(len(f(20, 10)), 184756)
    def test_exhaustive_small(self):
        for n in range(1, 9):
            for k in range(1, n + 1):
                self.assertEqual(norm(f(n, k)), expected(n, k), f"n={n}, k={k}")

unittest.main(verbosity=2)
