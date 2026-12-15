# Longest Valid Parentheses

Given a string containing just the characters `'('` and `')'`, return the length of the longest valid (well-formed) parentheses substring.

| Input      | Output | Why                        |
|------------|--------|----------------------------|
| `"(()"`    | 2      | longest valid is `"()"`    |
| `")()())"` | 4      | longest valid is `"()()"`  |
| `""`       | 0      | empty string               |

Constraints: `0 <= s.length <= 3 * 10^4`, and every `s[i]` is `'('` or `')'`.

## Approach: two-pass counter scan

**Left to right.** Keep two counters, `open` and `close`.

- When `open == close`, the characters since the last reset form a balanced substring of length `2 * close`, so update the answer.
- When `close > open`, there is an unmatched `)`. No valid substring can cross it, so reset both counters to 0.

This pass misses one case: when `(` keeps outnumbering `)` until the end, as in `"(()"`, the counters never become equal, so the inner `"()"` is never counted.

**Right to left.** Run the mirror image: update the answer when `open == close`, and reset when `open > close`. Here an unmatched `(` is the barrier, so the left-heavy cases from the first pass are caught.

Every valid substring is found by at least one of the two passes, and the answer is the larger result.

Walkthrough of `")()())"` (left to right):

| char | open | close | action           | best |
|------|------|-------|------------------|------|
| `)`  | 0    | 1     | close > open, reset | 0 |
| `(`  | 1    | 0     |                  | 0    |
| `)`  | 1    | 1     | balanced, 2      | 2    |
| `(`  | 2    | 1     |                  | 2    |
| `)`  | 2    | 2     | balanced, 4      | 4    |
| `)`  | 2    | 3     | close > open, reset | 4 |

## Complexity

- **Time:** O(n). Two linear passes over the string.
- **Space:** O(1). Only four integer counters, no stack or DP array.

(The common stack solution is also O(n) time but uses O(n) space.)

## Usage

```bash
python solution.py ")()())"      # prints 4
```

```python
from solution import longest_valid_parentheses
longest_valid_parentheses("(()")  # 2
```

A LeetCode-style `Solution.longestValidParentheses` wrapper is included too.

## Tests

```bash
python -m unittest discover -s tests -v
```

The tests cover the three examples, edge cases (single characters, no valid pair, nested, concatenated, left-heavy strings that need the reverse pass, breaks in the middle, inputs at the maximum length of 30,000), and 2,000 random strings checked against a brute-force reference.

No dependencies beyond the Python 3 standard library.
