"""Wildcard pattern matching, built from scratch via dynamic
programming: checks whether a string fully matches a pattern that
may contain `?` (matches any single character) and `*` (matches
any sequence of characters, including an empty one)."""

from __future__ import annotations

__all__ = ["is_match"]


def is_match(text: str, pattern: str) -> bool:
    """Returns whether `text` fully matches `pattern`, where `?`
    in `pattern` matches exactly one character of `text` and `*`
    matches any sequence of characters (zero or more).

    `table[i][j]` holds whether the first `i` characters of `text`
    match the first `j` characters of `pattern`. The base case
    `table[0][0]` (empty matches empty) is true, and the rest of
    `table[0][j]` (empty text against a pattern prefix) is true
    exactly for prefixes made entirely of `*`, since only `*` can
    match zero characters. For a non-`*` pattern character, a
    match requires both the previous prefixes to have matched *and*
    the current characters to agree (`?` agrees with anything). For
    `*`, two possibilities are combined: either it matches zero
    characters (falling back to `table[i][j-1]`, as if the `*`
    weren't there at all) or it matches one more character of text
    on top of whatever it already matched (`table[i-1][j]`) - `*`
    being able to absorb either case is what makes a single `*`
    able to stand in for a sequence of any length.
    """
    m, n = len(text), len(pattern)
    table = [[False] * (n + 1) for _ in range(m + 1)]
    table[0][0] = True

    for j in range(1, n + 1):
        if pattern[j - 1] == "*":
            table[0][j] = table[0][j - 1]

    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if pattern[j - 1] == "*":
                table[i][j] = table[i][j - 1] or table[i - 1][j]
            elif pattern[j - 1] == "?" or pattern[j - 1] == text[i - 1]:
                table[i][j] = table[i - 1][j - 1]

    return table[m][n]
