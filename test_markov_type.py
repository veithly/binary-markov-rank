"""Independent enumeration of binary alphabets and exact inverse tests."""
from collections import defaultdict
from itertools import product
from random import Random
import unittest

from markov_type import rank, signature, size, unrank


class Tests(unittest.TestCase):
    def test_every_word(self):
        for length in range(1, 13):
            groups = defaultdict(list)
            for chars in product("01", repeat=length):
                word = "".join(chars)
                counts = tuple(sum(word[i:i+2] == pair for i in range(length - 1))
                               for pair in ("00", "01", "10", "11"))
                key = (int(word[0]), counts)
                self.assertEqual(signature(word), key)
                groups[key].append(word)
            for key, words in groups.items():
                self.assertEqual(size(*key), len(words))
                for i, word in enumerate(words):
                    self.assertEqual(rank(word), i)
                    self.assertEqual(unrank(*key, i), word)

    def test_all_small_tables(self):
        bysig = defaultdict(int)
        for length in range(1, 10):
            for w in product("01", repeat=length):
                bysig[signature("".join(w))] += 1
        for counts in product(range(9), repeat=4):
            if sum(counts) <= 8:
                for s in (0, 1):
                    self.assertEqual(size(s, counts), bysig[s, counts])

    def test_random_access(self):
        rng = Random(85)
        for _ in range(150):
            word = "".join(rng.choice("01") for _ in range(rng.randrange(1, 600)))
            key = signature(word)
            i = rng.randrange(size(*key))
            selected = unrank(*key, i)
            self.assertEqual(signature(selected), key)
            self.assertEqual(rank(selected), i)
            self.assertEqual(unrank(*key, rank(word)), word)

    def test_non_paths(self):
        self.assertEqual(size(1, (1, 0, 0, 1)), 0)
        self.assertEqual(size(0, (0, 0, 0, 3)), 0)
        self.assertEqual(size(0, (0, 3, 1, 0)), 0)
        with self.assertRaises(IndexError):
            unrank(0, (2, 0, 0, 1), 0)

    def test_wrong_args(self):
        for w in ("", "2", "100 ", None):
            with self.assertRaises(ValueError):
                rank(w)
        with self.assertRaises(IndexError):
            unrank(1, (0, 0, 0, 0), 1)
        with self.assertRaises(ValueError):
            size(0, (0, 0, -1, 0))
        with self.assertRaises(ValueError):
            size(3, (0, 0, 1, 0))
        with self.assertRaises(TypeError):
            size(0, (0, 0, 1.2, 0))

    def test_constant_and_large(self):
        self.assertEqual(size(1, (0, 0, 0, 500)), 1)
        self.assertEqual(rank("1" * 501), 0)
        self.assertEqual(unrank(0, (501, 0, 0, 0), 0), "0" * 502)
        total = size(0, (100, 90, 90, 100))
        self.assertGreater(total, 2**300)
        self.assertEqual(rank(unrank(0, (100, 90, 90, 100), total-1)), total-1)


if __name__ == "__main__":
    unittest.main()
