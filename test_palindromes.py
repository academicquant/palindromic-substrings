import random
import unittest

from palindromes import count_palindromic_substrings, longest_palindromic_substring, distinct_palindromes


def slow_all(s):
    return [(i, j) for i in range(len(s)) for j in range(i, len(s)) if s[i:j + 1] == s[i:j + 1][::-1]]


class PalindromeTests(unittest.TestCase):
    def test_known_answers(self):
        self.assertEqual(count_palindromic_substrings("abc"), 3)
        self.assertEqual(count_palindromic_substrings("aaa"), 6)
        self.assertEqual(longest_palindromic_substring("babad"), "bab")
        self.assertEqual(longest_palindromic_substring("cbbd"), "bb")
        self.assertEqual(longest_palindromic_substring(""), "")
        self.assertEqual(count_palindromic_substrings(""), 0)

    def test_against_checking_every_substring(self):
        rng = random.Random(1)
        for _ in range(3000):
            s = "".join(rng.choice("ab" if rng.random() < 0.5 else "abc") for _ in range(rng.randint(0, 14)))
            spans = slow_all(s)
            self.assertEqual(count_palindromic_substrings(s), len(spans))
            self.assertEqual(distinct_palindromes(s), {s[i:j + 1] for i, j in spans})
            longest = max((j - i for i, j in spans), default=-1)
            first = min((i for i, j in spans if j - i == longest), default=0)
            self.assertEqual(longest_palindromic_substring(s), s[first:first + longest + 1])

    def test_long_run_of_one_letter(self):
        s = "a" * 2000
        self.assertEqual(count_palindromic_substrings(s), 2000 * 2001 // 2)
        self.assertEqual(longest_palindromic_substring(s), s)


if __name__ == "__main__":
    unittest.main()
