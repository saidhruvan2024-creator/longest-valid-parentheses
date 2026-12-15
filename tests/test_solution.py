import random
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from solution import Solution, longest_valid_parentheses  # noqa: E402


def brute_force(s: str) -> int:
    """O(n^2) reference: check every substring start with a running balance."""
    best = 0
    for i in range(len(s)):
        bal = 0
        for j in range(i, len(s)):
            bal += 1 if s[j] == "(" else -1
            if bal < 0:
                break
            if bal == 0:
                best = max(best, j - i + 1)
    return best


class TestExamples(unittest.TestCase):
    def test_example_1(self):
        self.assertEqual(longest_valid_parentheses("(()"), 2)

    def test_example_2(self):
        self.assertEqual(longest_valid_parentheses(")()())"), 4)

    def test_example_3_empty(self):
        self.assertEqual(longest_valid_parentheses(""), 0)

    def test_class_wrapper(self):
        self.assertEqual(Solution().longestValidParentheses(")()())"), 4)


class TestEdgeCases(unittest.TestCase):
    def test_single_chars(self):
        self.assertEqual(longest_valid_parentheses("("), 0)
        self.assertEqual(longest_valid_parentheses(")"), 0)

    def test_no_valid_pair(self):
        self.assertEqual(longest_valid_parentheses(")("), 0)
        self.assertEqual(longest_valid_parentheses("(((((("), 0)
        self.assertEqual(longest_valid_parentheses("))))))"), 0)

    def test_simple_pair(self):
        self.assertEqual(longest_valid_parentheses("()"), 2)

    def test_nested(self):
        self.assertEqual(longest_valid_parentheses("((()))"), 6)

    def test_concatenated(self):
        self.assertEqual(longest_valid_parentheses("()()()"), 6)
        self.assertEqual(longest_valid_parentheses("()(())"), 6)

    def test_left_heavy_needs_reverse_pass(self):
        self.assertEqual(longest_valid_parentheses("(()"), 2)
        self.assertEqual(longest_valid_parentheses("((()()"), 4)

    def test_broken_in_middle(self):
        self.assertEqual(longest_valid_parentheses("()(()"), 2)
        self.assertEqual(longest_valid_parentheses("())()()"), 4)

    def test_max_length_input(self):
        n = 3 * 10**4
        self.assertEqual(longest_valid_parentheses("()" * (n // 2)), n)
        self.assertEqual(longest_valid_parentheses("(" * (n // 2) + ")" * (n // 2)), n)
        self.assertEqual(longest_valid_parentheses("(" * n), 0)

    def test_random_against_brute_force(self):
        rng = random.Random(2026)
        for _ in range(2000):
            s = "".join(rng.choice("()") for _ in range(rng.randint(0, 20)))
            self.assertEqual(longest_valid_parentheses(s), brute_force(s), s)


if __name__ == "__main__":
    unittest.main()
