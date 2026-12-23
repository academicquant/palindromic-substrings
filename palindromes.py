"""Palindromic substrings by expanding around every centre, O(n^2) time and O(1) space."""


def _centres(s):
    # A string of length n has 2n - 1 centres: each letter, and each gap between two letters.
    n = len(s)
    for c in range(2 * n - 1):
        lo, hi = c // 2, c // 2 + c % 2
        while lo >= 0 and hi < n and s[lo] == s[hi]:
            yield lo, hi
            lo -= 1
            hi += 1


def count_palindromic_substrings(s):
    """Every palindrome is counted once per position, so "aaa" gives 6."""
    return sum(1 for _ in _centres(s))


def longest_palindromic_substring(s):
    """The leftmost of the longest ones, or "" for an empty string."""
    best = (0, -1)
    for lo, hi in _centres(s):
        if hi - lo > best[1] - best[0] or (hi - lo == best[1] - best[0] and lo < best[0]):
            best = (lo, hi)
    return s[best[0]:best[1] + 1]


def distinct_palindromes(s):
    return {s[lo:hi + 1] for lo, hi in _centres(s)}
