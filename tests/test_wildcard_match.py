import fnmatch
import random

from wildcard_matching_dp import is_match


class TestKnownExamples:
    def test_a_plain_mismatch(self):
        assert is_match("aa", "a") is False

    def test_a_lone_star_matches_anything(self):
        assert is_match("aa", "*") is True

    def test_a_question_mark_mismatch(self):
        assert is_match("cb", "?a") is False

    def test_a_star_absorbing_a_middle_section(self):
        assert is_match("adceb", "*a*b") is True

    def test_a_pattern_that_does_not_match(self):
        assert is_match("acdcb", "a*c?b") is False

    def test_an_exact_match_with_no_wildcards(self):
        assert is_match("abc", "abc") is True


class TestEmptyStrings:
    def test_two_empty_strings_match(self):
        assert is_match("", "") is True

    def test_an_empty_text_matches_a_pattern_of_only_stars(self):
        assert is_match("", "*") is True
        assert is_match("", "**") is True

    def test_an_empty_text_does_not_match_a_question_mark(self):
        assert is_match("", "?") is False


class TestRandomStressAgainstFnmatch:
    def test_many_random_text_pattern_pairs_match_pythons_own_fnmatch(self):
        """The core correctness property: Python's own fnmatch
        module implements the identical '?' and '*' wildcard
        semantics (for patterns without '[' character classes),
        so comparing against it across many random text/pattern
        combinations is a strong independent cross-check of the
        DP table's correctness."""
        rng = random.Random(1)
        for _ in range(300):
            text = "".join(rng.choice("ab") for _ in range(rng.randint(0, 6)))
            pattern = "".join(rng.choice("ab?*") for _ in range(rng.randint(0, 6)))
            assert is_match(text, pattern) == fnmatch.fnmatchcase(text, pattern)
