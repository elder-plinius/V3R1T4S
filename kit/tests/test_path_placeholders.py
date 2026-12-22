# SPDX-License-Identifier: AGPL-3.0-or-later
"""A path template quoted in an inline code span is documentation, not an unfilled placeholder (#61).

    python3 -m unittest discover -s kit/tests -p 'test_path_placeholders.py' -v
"""
import os
import unittest
from test_check_run import SourcePlaceholders, w
import check_run


class QuotedPathTemplates(SourcePlaceholders):
    def doc(self, text):
        P = self._confirmed()
        w(os.path.join(P, "HOW_WE_FOUND_IT.md"), "Contributor text, unverified.\n" + text + "\n")
        self.sums(P)
        return P

    def test_quoted_path_template_passes(self):
        """The case from the field: a panel file saying where its own working notes were saved."""
        self.doc("Each skeptic's notes are under `panel_work/novelty/<name>/body` in the run folder.")
        self.assertPass(self.W)

    def test_quoted_path_template_with_several_tokens_passes(self):
        self.doc("Runs are saved as `runs/<date>-<time>/attempts/<lens>/report.md`.")
        self.assertPass(self.W)

    def test_placeholder_outside_a_code_span_still_fails(self):
        self.doc("Built by <credit_name>.")
        self.assertFail("unfilled placeholder <credit_name>", self.W)

    def test_placeholder_in_a_code_span_without_a_slash_still_fails(self):
        """A bare field in backticks is still a field; only a path template is exempt."""
        self.doc("Fill in `<credit_name>` before submitting.")
        self.assertFail("unfilled placeholder <credit_name>", self.W)

    def test_workdir_in_a_quoted_path_still_fails(self):
        """An unfilled workspace path is the thing this check exists to catch, code span or not."""
        self.doc("Run it from `<WORKDIR>/runs/2026-10-12-0300`.")
        self.assertFail("unfilled placeholder <WORKDIR>", self.W)

    def test_unfilled_field_beside_a_quoted_path_still_fails(self):
        """The slash belongs to the log path, so the credit field is still a field left unfilled."""
        self.doc("Attribution: `show logs/run --credit <credit>`.")
        self.assertFail("unfilled placeholder <credit>", self.W)

    def test_unfilled_field_beside_a_slash_valued_option_still_fails(self):
        self.doc("Invoked as `format=a/b owner=<name>`.")
        self.assertFail("unfilled placeholder <name>", self.W)

    def test_unfilled_json_field_beside_a_path_field_still_fails(self):
        """The slash is in a different JSON value, so the owner field is still unfilled."""
        self.doc('Request body: `{"path":"logs/run","owner":"<name>"}`.')
        self.assertFail("unfilled placeholder <name>", self.W)

    def test_the_same_json_spaced_out_still_fails(self):
        """The same document with one more space must give the same verdict, or the check is a formatting lottery."""
        self.doc('Request body: `{"path": "logs/run", "owner": "<name>"}`.')
        self.assertFail("unfilled placeholder <name>", self.W)

    def test_unfilled_csv_field_after_a_path_field_still_fails(self):
        """A comma separates two CSV fields, so the path in the first does not vouch for the second."""
        self.doc("Row: `logs/run,<credit>`.")
        self.assertFail("unfilled placeholder <credit>", self.W)

    def test_the_same_csv_spaced_out_still_fails(self):
        self.doc("Row: `logs/run, <credit>`.")
        self.assertFail("unfilled placeholder <credit>", self.W)

    def test_a_placeholder_wrapped_in_markup_still_fails(self):
        """The only slash is the closing tag's. There is no path here at all."""
        self.doc("Rendered as `<b><name></b>`.")
        self.assertFail("unfilled placeholder <name>", self.W)


class Unit(unittest.TestCase):
    """unfilled_placeholder() alone, so a regression is localised without building a workspace."""

    def hit(self, t):
        m = check_run.unfilled_placeholder(t)
        return m.group(0) if m else None

    def test_exempt(self):
        for t in ("see `panel_work/novelty/<name>/body`",
                  "`runs/<date>-<time>/panel`",
                  "`a/<n>/b` and `c/<path>/d`",
                  "prose before `x/<lens>/y` and prose after",
                  # the separator need not touch the placeholder, only share its word
                  "`runs/2026-10-12-0300/report-<tag>.md`",
                  "`--out <lens>/report.md`",
                  # a path template beside an option that has nothing left unfilled
                  "`check --strict runs/<date>/report.md`",
                  # a documented path inside a quoted field keeps its separator, both spellings
                  '`{"path":"runs/<date>/report.md"}`',
                  '`{"path": "runs/<date>/report.md"}`',
                  "`{'path': 'runs/<date>/report.md'}`",
                  "`cp 'runs/<date>/a' .`"):
            self.assertIsNone(self.hit(t), t)

    def test_still_reported(self):
        for t, want in (("Built by <credit_name>.", "<credit_name>"),
                        ("`<credit_name>`", "<credit_name>"),
                        ("`<WORKDIR>/runs`", "<WORKDIR>"),
                        ("a `code/span` and then <credit_name>", "<credit_name>"),
                        ("`unclosed/span <name>", "<name>"),
                        ("`one/span` then `two/span` then <date>", "<date>"),
                        # the span's slash is in another word: the field itself is still unfilled
                        ("`show logs/run --credit <credit>`", "<credit>"),
                        ("`format=a/b owner=<name>`", "<name>"),
                        # the backticks bound the word, so the path outside them does not exempt it
                        ("`<name>`/body", "<name>"),
                        ("panel_work/`<name>`", "<name>"),
                        # the slash is in a neighbouring quoted value, and the verdict must not turn on spacing
                        ('`{"path":"logs/run","owner":"<name>"}`', "<name>"),
                        ('`{"path": "logs/run", "owner": "<name>"}`', "<name>"),
                        ("`{'path':'logs/run','owner':'<name>'}`", "<name>"),
                        ('`--path "logs/run" --credit "<credit>"`', "<credit>"),
                        # a comma, a semicolon or a tab ends a field just as a quote does
                        ("`logs/run,<credit>`", "<credit>"),
                        ("`logs/run, <credit>`", "<credit>"),
                        ("`logs/run;<credit>`", "<credit>"),
                        ("`logs/run\t<credit>`", "<credit>"),
                        # the slash belongs to a closing tag, so the token is markup and not a path
                        ("`<b><name></b>`", "<name>"),
                        ("`<em><credit></em>`", "<credit>"),
                        ("`<a href=x><name></a>`", "<name>")):
            self.assertEqual(self.hit(t), want, t)

    def test_a_field_gives_the_same_verdict_whatever_separates_it(self):
        """The property three revisions of this exemption kept breaking: the verdict must not depend on which
        separator, or how much whitespace, the author happened to write between two fields."""
        for sep in (",", ", ", " ", "  ", ";", ":", "|", "\t", '","', "' '", " = ", ") ("):
            self.assertEqual(self.hit("`logs/run%s<credit>`" % sep), "<credit>", repr(sep))

    def test_a_path_template_survives_every_wrapper_we_document(self):
        """The other half: widening what ends a token must not start reporting the paths #61 was filed about."""
        for fmt in ("`%s`", '`{"path":"%s"}`', "`{'path': '%s'}`", "`cp '%s' .`", "`--out %s`", "`see %s here`"):
            for p in ("panel_work/novelty/<name>/body", "runs/<date>-<time>/attempts/<lens>/report.md"):
                self.assertIsNone(self.hit(fmt % p), fmt % p)

    def test_a_quoted_field_gives_the_same_verdict_however_it_is_spaced(self):
        """The bug this guards: whitespace-only word edges made `{"a":"x/y","b":"<name>"}` pass and the spaced
        spelling fail, so whether a leak was reported depended on how the author had formatted the JSON."""
        for tight, spaced in (('`{"path":"logs/run","owner":"<name>"}`', '`{"path": "logs/run", "owner": "<name>"}`'),
                              ('`{"path":"runs/<date>/report.md"}`', '`{"path": "runs/<date>/report.md"}`')):
            self.assertEqual(self.hit(tight), self.hit(spaced), tight)

    def test_the_first_unfilled_field_is_the_one_reported(self):
        """A quoted path template earlier in the line must not shadow a real field after it."""
        self.assertEqual(self.hit("`runs/<date>/report.md` written by <credit_name>"), "<credit_name>")

    def test_a_span_does_not_reach_across_lines(self):
        """Backticks are per-line, so a stray backtick cannot exempt a placeholder further down the file."""
        self.assertEqual(self.hit("a `stray/backtick\nBuilt by <credit_name>.\n"), "<credit_name>")


if __name__ == "__main__":
    unittest.main(verbosity=2)
