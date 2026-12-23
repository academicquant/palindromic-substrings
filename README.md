# Palindromic substrings in Python: count them, find the longest

I think this is one of the easiest questions to overthink. You're asked to count the palindromic substrings of a string, or find the longest one, and it's tempting to reach for dynamic programming straight away. But there's a shorter way, which is to stand in the middle of every possible palindrome and grow outwards for as long as the two ends match.

```python
from palindromes import count_palindromic_substrings, longest_palindromic_substring

count_palindromic_substrings("aaa")      # 6: a, a, a, aa, aa, aaa
longest_palindromic_substring("babad")   # "bab" (the leftmost of the longest)
longest_palindromic_substring("cbbd")    # "bb"
```

## Why there are 2n - 1 centres

A palindrome of odd length has a letter in the middle and one of even length has a gap there, so a string of n letters has n centres of the first kind and n - 1 of the second. I've written them as one loop over 2n - 1 numbers, where the even ones are letters and the odd ones are gaps, because I find that's the part people get slightly wrong when they write two loops. Every step outwards finds one more palindrome, so counting them and finding the longest both come out of the same walk. It's O(n^2) time in the worst case (a long run of one letter) and you don't need any extra memory.

## Tests

Run `python3 -m unittest test_palindromes`, standard library only. The main test makes 3,000 random strings and checks every answer against a slow version that looks at every substring and reverses it. That includes the count, the set of distinct palindromes and which longest one comes first. There's also a run of 2,000 copies of one letter, where the answer has to be 2000 x 2001 / 2.

## More practice

I've drawn the centres step by step, with the problem in six languages, at https://academicquant.co.uk/coding-count-palindromic-substrings?utm_source=github&utm_medium=post&utm_campaign=github-palindromic-substrings

MIT licence.
