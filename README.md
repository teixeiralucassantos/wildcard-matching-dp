# wildcard-matching-dp

Wildcard pattern matching, built entirely from scratch via dynamic
programming: `?` matches any single character, `*` matches any
sequence of characters (including an empty one).

## Decisions worth knowing

- **A `*` combines two possibilities into one DP transition**:
  either it matches zero characters (falling back to
  `table[i][j-1]`, as if the `*` weren't there) or it absorbs one
  more character of text on top of whatever it already matched
  (`table[i-1][j]`). Being able to take either path is what lets a
  single `*` stand in for a sequence of any length, from empty to
  the rest of the string.
- **The first row (`table[0][j]`, empty text against a pattern
  prefix) is true only for prefixes made entirely of `*`** - every
  other pattern character requires at least one character of text
  to match against, so an empty text can only ever satisfy a run
  of zero-or-more wildcards from the very start.
- **`?` and a literal character share the same DP transition**
  (`table[i][j] = table[i-1][j-1]` when they agree) - `?` simply
  agrees with every possible character, so no special-casing is
  needed beyond the equality check itself.

## Usage

```python
from wildcard_matching_dp import is_match

is_match("adceb", "*a*b")   # True
is_match("acdcb", "a*c?b")  # False
```

## Tests

`pytest` (10 tests) plus an end-to-end demo: a file-search glob-
matching scenario, a license-plate single-character-wildcard
scenario, the classic textbook examples, empty-string edge cases,
and 300 random text/pattern pairs matched against Python's own
`fnmatch` module.

- `test_many_random_text_pattern_pairs_match_pythons_own_fnmatch`
  is the strongest available correctness check - cross-verifying
  against an independent, battle-tested implementation of the same
  wildcard semantics rather than just another version of the same
  DP approach.

## Known limitations

- This supports exactly `?` and `*`; it does not support the
  bracket character-class syntax (`[abc]`) that shell globs and
  Python's `fnmatch` also allow, which is why the random stress
  test restricts its generated patterns to `?`, `*`, and plain
  characters only.
- The DP table is O(m * n) in time and space; no space-optimized
  rolling-array variant is provided.
