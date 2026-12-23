import importlib.util, io, contextlib, itertools, unittest
spec = importlib.util.spec_from_file_location("lc", "/home/sabari/Desktop/dsa/M1/04_letter_combinations.py")
lc = importlib.util.module_from_spec(spec)
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(lc)
f = lc.letter_combinations
K = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
def expected(d):
    return [] if not d else ["".join(p) for p in itertools.product(*(K[c] for c in d))]

class T(unittest.TestCase):
    def test_23(self): self.assertEqual(sorted(f("23")), sorted(expected("23")))
    def test_single_7(self): self.assertEqual(sorted(f("7")), ["p","q","r","s"])
    def test_79_count(self): self.assertEqual(len(f("79")), 16)
    def test_77_has_ss(self): self.assertIn("ss", f("77"))
    def test_244(self): self.assertEqual(sorted(f("244")), sorted(expected("244")))
    def test_empty(self): self.assertEqual(f(""), [])
    def test_max_len_4(self): self.assertEqual(sorted(f("7979")), sorted(expected("7979")))
    def test_results_are_strings(self):
        self.assertTrue(all(isinstance(s, str) for s in f("2")))
unittest.main(verbosity=2)
