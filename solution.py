"""Longest Valid Parentheses.

Given a string containing just the characters '(' and ')', return the length
of the longest valid (well-formed) parentheses substring.
"""


def longest_valid_parentheses(s: str) -> int:
    """Return the length of the longest well-formed parentheses substring.

    Two-pass counter scan: O(n) time, O(1) extra space.

    Left to right, count '(' and ')'. When they are equal, the window since the
    last reset is balanced; when ')' outnumbers '(', no valid substring can
    extend past this point, so reset. This misses cases where '(' never stops
    outnumbering ')' (e.g. "(()"), so a mirrored right-to-left pass covers them.
    """
    best = 0

    open_count = close_count = 0
    for ch in s:
        if ch == "(":
            open_count += 1
        else:
            close_count += 1
        if open_count == close_count:
            best = max(best, 2 * close_count)
        elif close_count > open_count:
            open_count = close_count = 0

    open_count = close_count = 0
    for ch in reversed(s):
        if ch == "(":
            open_count += 1
        else:
            close_count += 1
        if open_count == close_count:
            best = max(best, 2 * open_count)
        elif open_count > close_count:
            open_count = close_count = 0

    return best


class Solution:
    """LeetCode-style wrapper."""

    def longestValidParentheses(self, s: str) -> int:  # noqa: N802
        return longest_valid_parentheses(s)


if __name__ == "__main__":
    import sys

    text = sys.argv[1] if len(sys.argv) > 1 else sys.stdin.readline().strip()
    print(longest_valid_parentheses(text))
