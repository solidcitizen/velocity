"""Scenario checks for the operator's words on a closed Check-in Desk ask."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
TOOL = ROOT / "templates/render-checkin-desk.py"
RECORDS = ROOT / "templates/project-records.py"


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


desk = load(TOOL, "desk")
records = load(RECORDS, "records")
SINCE = "2026-12-09"


def desk_data(*entries):
    return {"project": "Example", "operator": "Owner", "tz_label": "PT", "maintainer": "Lead",
            "updated": "2026-12-10T09:00", "entries": list(entries)}


def closed(n=1, state="answered", on="2026-12-10", **extra):
    return dict({"id": n, "kind": "decide", "state": state, "title": f"Ask {n}",
                 "answered_on": on, "ruling": "Go ahead"}, **extra)


WORDS = {"operator_words": "Yes, go ahead with A.", "given_in": {"channel": "chat", "ref": "msg 42"}}


class OperatorWordsTests(unittest.TestCase):
    def test_default_mode_accepts_closure_with_and_without_fields(self):
        data = desk_data(closed(1), closed(2, **WORDS, recorded_by="Lead session"))
        self.assertEqual(desk.validate(data), [])

    def test_malformed_fields_are_rejected_without_strict_mode(self):
        cases = {
            "bad channel": dict(WORDS, given_in={"channel": "carrier pigeon", "ref": "x"}),
            "empty ref": dict(WORDS, given_in={"channel": "chat", "ref": " "}),
            "missing ref": dict(WORDS, given_in={"channel": "chat"}),
            "given_in not an object": dict(WORDS, given_in="chat"),
            "empty words": dict(WORDS, operator_words="  "),
            "non-string words": dict(WORDS, operator_words=7),
            "words without given_in": {"operator_words": "Yes"},
            "given_in without words": {"given_in": WORDS["given_in"]},
            "empty recorded_by": dict(WORDS, recorded_by=""),
        }
        for name, extra in cases.items():
            for state in ("answered", "withdrawn"):
                with self.subTest(case=name, state=state):
                    errors = desk.validate(desk_data(closed(state=state, **extra)))
                    self.assertTrue(errors, name)
        errors = desk.validate(desk_data(closed(operator_words="Yes")))
        self.assertTrue(any("go together" in e for e in errors))

    def test_strict_mode_requires_words_on_or_after_the_date(self):
        for on in (SINCE, "2026-12-10", "2026-12-09T08:00"):
            with self.subTest(on=on):
                errors = desk.validate(desk_data(closed(on=on)), require_operator_words_since=SINCE)
                self.assertEqual(len(errors), 1)
                self.assertIn("operator_words", errors[0])
        self.assertEqual(desk.validate(desk_data(closed(on=SINCE, **WORDS)),
                                       require_operator_words_since=SINCE), [])

    def test_strict_mode_refuses_a_relayed_closure(self):
        relayed = dict(WORDS, given_in={"channel": "relayed", "ref": "session abc"})
        errors = desk.validate(desk_data(closed(**relayed)), require_operator_words_since=SINCE)
        self.assertEqual(len(errors), 1)
        self.assertIn("a relayed report is not the operator's answer; confirm it first-hand before closing", errors[0])
        # Without the switch a relayed closure is a valid record.
        self.assertEqual(desk.validate(desk_data(closed(**relayed))), [])

    def test_strict_mode_accepts_earlier_closure_and_marks_it(self):
        data = desk_data(closed(1, on="2026-12-08"), closed(2, on="2026-12-10", **WORDS))
        self.assertEqual(desk.validate(data, require_operator_words_since=SINCE), [])
        page = desk.render(data, require_operator_words_since=SINCE)
        self.assertEqual(page.count("words not recorded"), 1)
        self.assertNotIn("words not recorded", desk.render(data))

    def test_strict_mode_accepts_withdrawn_without_words_and_does_not_mark_it(self):
        data = desk_data(closed(1, state="withdrawn", on="2026-12-10"))
        self.assertEqual(desk.validate(data, require_operator_words_since=SINCE), [])
        self.assertNotIn("words not recorded", desk.render(data, require_operator_words_since=SINCE))

    def test_rendering_shows_words_source_and_relayed_wording(self):
        data = desk_data(
            closed(1, operator_words="Fine <b>& go</b>", given_in={"channel": "email", "ref": "[thread](https://example.com/t)"},
                   recorded_by="Lead session"),
            closed(2, operator_words="Reported yes", given_in={"channel": "relayed", "ref": "agent X"}))
        page = desk.render(data)
        self.assertIn('<strong>Words:</strong> “Fine &lt;b&gt;&amp; go&lt;/b&gt;”', page)
        self.assertIn('<span class="src">(email: <a href="https://example.com/t">thread</a>, recorded by Lead session)</span>', page)
        self.assertIn('<span class="src">(relayed, not first-hand: agent X)</span>', page)
        self.assertIn(".words", page.split("</style>")[0])

    def test_cli_rejects_a_bad_date_and_enforces_the_switch(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "desk.json"
            path.write_text(json.dumps(desk_data(closed(on="2026-12-10"))))
            run = lambda *a: subprocess.run([sys.executable, str(TOOL), str(path), "--check", *a],
                                            capture_output=True, text=True)
            self.assertEqual(run().returncode, 0)
            self.assertEqual(run("--require-operator-words-since", "2026-12-11").returncode, 0)
            self.assertEqual(run("--require-operator-words-since", SINCE).returncode, 1)
            bad = run("--require-operator-words-since", "next week")
            self.assertEqual(bad.returncode, 2)
            self.assertIn("YYYY-MM-DD", bad.stderr)


class RecordsHelperTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name).resolve() / "project"
        result = subprocess.run([sys.executable, str(RECORDS), "init", str(self.root), "--project-id", "example-app",
                                 "--project", "Example App", "--operator", "Owner", "--maintainer", "Lead"],
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def config_with(self, value):
        path = self.root / "records.json"
        config = json.loads(path.read_text())
        config["desk_requires_operator_words_since"] = value
        records.write(path, config)

    def test_non_date_value_is_rejected(self):
        for value in ("soon", "2026-13-40", "2026-1-5", 20261209, True, ""):
            with self.subTest(value=value):
                self.config_with(value)
                with self.assertRaises(records.RecordError):
                    records.load_config(self.root)

    def test_value_is_enforced_on_the_desk_and_can_combine_with_levels(self):
        config = records.load_config(self.root)
        config["desk_requires_operator_words_since"] = SINCE
        config["desk_requires_decision_levels"] = True
        records.write(self.root / "records.json", config)
        config = records.load_config(self.root)
        entry = closed(on="2026-12-10")
        data = dict(records.sources(self.root, config)["desk"], entries=[entry])
        with self.assertRaises(records.RecordError) as raised:
            records.validate("desk", data, config)
        self.assertIn("operator_words", str(raised.exception))
        data["entries"] = [dict(entry, **WORDS)]
        records.validate("desk", data, config)
        # Without the key the same closure is accepted.
        records.validate("desk", dict(data, entries=[entry]), dict(config, desk_requires_operator_words_since=None))
        # The work resource never receives the option.
        work = records.sources(self.root, config)["work"]
        records.validate("work", work, config)


if __name__ == "__main__":
    unittest.main()
