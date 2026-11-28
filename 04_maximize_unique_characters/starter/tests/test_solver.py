import unittest
from itertools import combinations
from validator import valid_words, to_mask
from solver import solve, score

class TestUniqueWords(unittest.TestCase):
    def test_p1_duplicate_rejection(self):
        self.assertFalse(valid_words(['aa']))
        self.assertFalse(valid_words(['ab','bc']))
        self.assertTrue(valid_words(['ab','cd','4']))
        self.assertFalse(valid_words(['AB']))

    def test_p2_small_exact(self):
        data=['ab','bc','cd']
        result=solve(data)
        self.assertTrue(valid_words(result))
        self.assertEqual(score(result),4)

    def test_p2_against_brute_force(self):
        data=['a','bc','cd','ef','fg','9','a0']
        oracle=max((sum(map(len, pick)) for size in range(len(data)+1)
                    for pick in combinations(data,size) if valid_words(list(pick))),default=0)
        self.assertEqual(score(solve(data)),oracle)

    def test_p3_bitmask(self):
        self.assertEqual(to_mask('a0'), 1 | (1 << 26))
        self.assertIsNone(to_mask('aaa'))
        self.assertIsNone(to_mask('A'))

    def test_p4_months_and_duplicates(self):
        months='jan feb mar apr may jun jul aug sep oct nov dec'.split()
        res=solve(months)
        self.assertTrue(valid_words(res))
        self.assertEqual(score(res),12)
        self.assertEqual(score(solve(['a']*1000 + ['0']*1000)),2)

if __name__ == '__main__': unittest.main()
