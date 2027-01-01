"""Exercise the documented report example and CLI without touching a project."""
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest


SCRIPT = Path(__file__).resolve().with_name("report.py")
GUIDE = SCRIPT.parents[1] / "references" / "reporting.md"


class ReportTests(unittest.TestCase):
    def setUp(self):
        guide = GUIDE.read_text(encoding="utf-8")
        self.data = json.loads(guide.split("```json\n")[1].split("```")[0])
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = Path(temp.name).resolve()
        self.chat = self.folder / "chat.md"
        self.report = self.folder / "final-report.md"
        self.proposal = self.folder / "modernization.md"

    def cli(self, *options, invalid=False, raw=None, cwd=None):
        source = self.folder / "report.json"
        source.write_text(raw or json.dumps(self.data), encoding="utf-8")
        result = subprocess.run([sys.executable, str(SCRIPT), str(source), *options],
                                capture_output=True, text=True, encoding="utf-8", cwd=cwd)
        self.assertEqual(result.returncode, 2 if invalid else 0, result.stderr)
        return result.stderr if invalid else result.stdout

    def test_current_links_are_relative_to_each_record(self):
        index = self.folder / "docs" / "current.md"
        index.parent.mkdir()
        index.write_text("[Run](../state.md)\n## History\n[Old](gone.md)")
        state = self.folder / "state.md"
        (self.folder / "other evidence.txt").touch()
        state.write_text('[Index](docs/current.md#current "Current") · [Remote](https://example.invalid)\n'
                         '[Dir](docs/) · [Spaced](<other evidence.txt>) · `[example](ignored.md)`\n'
                         '~~~\n[in code](not-real.md)\n~~~')
        self.data["modernization"][0]["proof"] += " [Results](two%20runs.txt)"
        self.cli("--write")
        args = ("--check", "--links", "docs/current.md")
        self.assertIn("modernization.md", self.cli(*args, cwd=self.folder, invalid=True))
        (self.folder / "two runs.txt").touch()
        self.cli(*args, cwd=self.folder)
        index.write_text("[Evidence](../two runs.txt)")
        self.assertIn("encode spaces", self.cli(*args, cwd=self.folder, invalid=True))
        index.write_text("[Run](../state.md)")
        for record in (index, state):
            original = record.read_text()
            record.write_text("[Missing](gone.md)")
            self.assertIn("gone.md", self.cli(*args, cwd=self.folder, invalid=True))
            record.write_text(original)
        self.data["links"] = "[Original](absent.md)"
        self.cli("--write")
        self.assertIn("final-report.md", self.cli(*args, cwd=self.folder, invalid=True))
        self.cli("--check")  # Historical verification needs no current project files.

    def test_broad_inventory_catches_a_workflow_missing_from_the_whole_report(self):
        (self.folder / "state.md").touch()
        index = self.folder / "index.md"
        index.write_text("## Current\n|Measure|Target|\n|---|---|\n|Export|9 s|\n"
                         "|[Import](#import)|6 s|\n## History\n|Workflow|Goal|\n|---|---|\n|Old|20 s|")
        args = ("--check", "--links", "index.md")
        self.cli("--write")
        self.assertIn("missing from inventory: Import", self.cli(*args, cwd=self.folder, invalid=True))
        index.write_text(index.read_text().replace("|Measure|Target|", "| Workflow | Goal and source |"))
        self.assertIn("missing from inventory: Import", self.cli(*args, cwd=self.folder, invalid=True))
        self.data["brief"]["scope"] = "focused"
        self.cli("--write")
        self.cli(*args, cwd=self.folder)
        self.data["brief"]["scope"] = "broad"
        row = dict(workflow="Import", coverage="objective", source="Entry action")
        self.data["inventory"].append(row)
        self.assertIn("engineering objective", self.cli(invalid=True))
        row.update(coverage="outside scope", reason="Focused on export")
        self.assertIn("broad inventory", self.cli(invalid=True))
        row.update(coverage="retired", reason="Import action removed at B. No remaining callers.")
        self.cli("--write")
        self.cli(*args, cwd=self.folder)
        self.assertIn(row["reason"], self.report.read_text())

    def test_check_only_cannot_hide_an_aspiration(self):
        self.data["goals"].append(dict(self.data["goals"][0], name="Import"))
        self.data["inventory"].append(dict(workflow="Import", coverage="check only",
                                           source="Smoke test", reason="Validation sample only"))
        self.cli()
        self.data["goals"].append(dict(self.data["goals"][1], name="Import"))
        self.assertIn("standalone requirement", self.cli(invalid=True))

    def test_alias_requires_equivalent_work_and_no_independent_benchmark(self):
        row = dict(workflow="Download", coverage="alias", source="Export button", objective="Missing")
        self.data["inventory"].append(row)
        row["reason"] = "Same worker."
        self.assertIn("bottleneck", self.cli(invalid=True))
        del row["reason"]
        row["counterexample"] = "Both labels name the same button, including on a cold start."
        row.update(bottleneck="The replay traced both waits to the same layout pass.",
                   conditions="Both measure layout on the same 100 pages with empty caches.",
                   decision="Retain reuse for both only if all 100 pages match.")
        self.assertIn("canonical engineering objective", self.cli(invalid=True))
        row.update(objective="Export")
        self.cli("--write")
        (self.folder / "state.md").touch()
        (self.folder / "index.md").write_text("|Workflow|Goal and source|\n|---|---|\n|Download|8 s|")
        error = self.cli("--check", "--links", "index.md", cwd=self.folder, invalid=True)
        self.assertIn("current benchmark cannot be an alias", error)
        for field in ("bottleneck", "conditions", "decision", "counterexample"):
            value = row.pop(field)
            self.assertIn(value, self.report.read_text())
            self.assertIn(field, self.cli(invalid=True))
            row[field] = value
        row["conditions"] = row["bottleneck"]
        self.assertIn("distinguish", self.cli(invalid=True))
        row["conditions"] = "Identical layout clocks on the same cold inputs."
        row["counterexample"] = row["conditions"]
        self.assertIn("distinguish", self.cli(invalid=True))
        row["counterexample"] = "One button under two labels."
        self.data["goals"].append(dict(self.data["goals"][0], name="Download"))
        self.assertIn("distinct goal", self.cli(invalid=True))
        self.data["goals"].pop()
        row["coverage"] = "shared"
        self.cli(invalid=True)
        row["coverage"] = "alias"
        self.data["inventory"].append(row)
        self.assertIn("duplicate inventory", self.cli(invalid=True))

    def test_user_work_incidents_must_survive_recovery_and_reply(self):
        event = dict(event="Temporary save failed.", impact="Unrelated work was at risk.",
                     evidence="Original stash IDs, file contents and staging match.", state="recovered")
        self.data["incidents"].append(event)
        chat = self.cli("--write")
        for body in (chat, self.report.read_text()):
            self.assertIn("Recovered incident", body)
            self.assertIn(event["evidence"], body)
        draft = self.folder / "draft.md"
        draft.write_text(chat.replace(event["impact"], ""))
        self.cli("--check-reply", str(draft), invalid=True)
        event.update(state="unresolved", evidence="Index contents unconfirmed.")
        self.assertIn("hold delivery", self.cli(invalid=True))
        self.data.update(delivery="paused")
        self.assertIn("blocker", self.cli(invalid=True))
        self.data.update(closing=dict(kind="blocker", reason="Unrelated changes need protection.",
                                      prerequisite="Confirm the original contents before recovery."))
        self.assertIn("Unresolved incident", self.cli())

    def test_numeric_outcomes_use_original_precision_and_rule(self):
        goal = self.data["goals"][1]
        result = dict(rule="median", values=["2.032", "2.016", "1.9376", "1.9758"], context="cold runs")
        goal.update(before="2.47 s", target="<2 s", result=result, gap="auto", status="achieved")
        self.assertIn("1.9959 s median, 2/4 passed, cold runs · consistency unproven", self.cli())
        result.update(values=["1.999999999999999999", "2", "1.8"])
        self.assertIn("1.999999999999999999 s median, 2/3 passed", self.cli())
        result.update(values=["1.9", "2.1"])
        self.assertIn("unrounded", self.cli(invalid=True))
        goal.update(status="improving")
        self.cli("--write")
        self.assertIn("strict limit missed", self.report.read_text())
        goal.update(target="≤2 s", status="achieved")
        self.cli()
        result.update(rule="each")
        self.assertIn("unrounded", self.cli(invalid=True))
        goal.update(result="2.00 s median")
        self.assertIn("automatic gap", self.cli(invalid=True))
        goal.update(gap="at boundary", result="2.00 s p50", target="<2 s cold")
        self.assertIn("unrounded", self.cli(invalid=True))

    def test_required_worst_sample_cannot_hide_behind_a_passing_median(self):
        goal = self.data["goals"][0]
        result = dict(rule="each", values=["7", "7", "9.01"], context="independent trials")
        goal.update(result=result, gap="auto", display="chat")
        self.assertIn("unrounded each", self.cli(invalid=True))
        result.update(values=["7", "8", "9"])
        self.assertIn("9 s worst, 3/3 passed", self.cli())

    def test_numerical_advice_requires_its_own_basis_and_decision(self):
        self.data["closing"] = dict(kind="targeted", reason="The remaining gap was 1 s.",
                                    prompt="3 hosted traces would settle this. Compare them after rollout.")
        self.assertNotIn("Why this threshold", self.cli())
        self.data["closing"]["prompt"] = "Check whether parsing stays above 4 s after rollout."
        self.assertIn("threshold", self.cli(invalid=True))
        threshold = dict(condition="parsing stays above 4 s", decision="Profile streaming if exceeded.")
        self.data["thresholds"].append(threshold)
        self.assertIn("basis", self.cli(invalid=True))
        threshold["basis"] = "Of the 9 s budget, other steps take about 5 s in ten matched runs."
        preview = self.cli("--write")
        self.assertIn(threshold["basis"], preview)
        self.assertIn(threshold["decision"], self.report.read_text())
        self.data["closing"]["prompt"] += " Also check if loading stays above 4 s."
        self.assertIn("threshold", self.cli(invalid=True))
        self.data["closing"]["prompt"] = "Check whether parsing stays above 4 s after rollout."
        self.data["reopen"] = "If retries exceed 10% of requests."
        self.assertIn("threshold", self.cli(invalid=True))
        self.data["reopen"] = "When the next trace arrives."
        threshold["condition"] = "over 1 s"
        self.assertIn("quote", self.cli(invalid=True))

    def remove_v14_fields(self):
        del self.data["brief"]["discovery"]
        del self.data["deferred"]

    def assessment(self):
        self.data.update(delivery="assessment", activity={
            "checkpoints": [], "experiments": [], "maintenance": [], "architecture": []})
        self.data["investigations"].pop(0)
        for goal in self.data["goals"]:
            goal["direction"] = "Test offline access with the network disabled."

    def test_assessment_identifies_findings_and_links_the_visual(self):
        self.assessment()
        (self.folder / "index.md").touch()
        (self.folder / "state.md").touch()
        args = ("--check", "--links", "index.md", "--reply", "assessment")
        self.cli("--write")
        visual = self.folder / "executive.html"
        visual.touch()
        self.assertIn("executive.html", self.cli(*args, cwd=self.folder, invalid=True))
        self.data["links"] += " · [Visual](executive.html)"
        chat = self.cli("--write")
        self.assertIn("Assessment complete", chat)
        self.assertIn("Capability | Current state | Recommended direction", chat)
        self.assertNotIn("Before → now", chat + self.report.read_text())
        self.assertIn("Test offline access", chat)
        self.assertIn("Recommended direction", self.report.read_text())
        self.assertIn("empty executive.html", self.cli(*args, cwd=self.folder, invalid=True))
        visual.write_text("<h1>Assessment</h1>")
        reply = self.cli(*args, cwd=self.folder)
        self.assertIn(f"]({visual.as_posix()})", reply.splitlines()[-1])
        visual.unlink()
        self.assertIn("executive.html", self.cli(*args, cwd=self.folder, invalid=True))
        del self.data["goals"][0]["direction"]
        self.assertIn("direction", self.cli(invalid=True))

    def test_pending_decision_is_distinct_from_a_complete_assessment(self):
        self.assessment()
        self.data["deferred"][0]["route"] = "decision"
        self.data["closing"] = dict(kind="architecture", reason="Older readers still need both formats.",
                                    prerequisite="Approve a compatibility study.")
        self.assertIn("Assessment ready for decision", self.cli())
        self.data["deferred"][0]["route"] = "study"
        self.data["closing"] = dict(kind="design", reason="Older readers need both formats.",
                                    prompt="Compare reader compatibility.")
        self.assertIn("Assessment with open questions", self.cli())

    def test_complete_assessment_still_surfaces_a_failed_requirement(self):
        self.assessment()
        self.data["goals"][0].update(status="open", entry="missed", change="unchanged",
                                     before="7 s", observed="same", target="≤5 s", gap="2 s over")
        self.assertIn("blocker first", self.cli(invalid=True))
        self.data["closing"] = dict(kind="blocker", reason="Export exceeded the limit.",
                                    prompt="Investigate the slow export locally.")
        chat = self.cli()
        self.assertIn("Assessment complete · 🔴 Unresolved system checks", chat)
        self.assertIn("🔴 Gap · Required", chat)
        self.assertNotIn("verified checkpoints", chat)

    def test_archive_preserves_version_fourteen_assessment(self):
        self.assessment()
        for goal in self.data["goals"]:
            del goal["direction"]
        self.data.update(version=14)
        self.data["links"] += " · [Visual](executive.html)"
        archived = runpy.run_path(str(SCRIPT))["render"](self.data, check_archive=True)
        for name, body in archived.items():
            (self.folder / name).write_text(body)
        self.assertIn("Before → now", archived["chat.md"])
        self.assertNotIn("executive.html", archived["chat.md"])
        self.cli("--check")
        self.cli("--check-reply", str(self.chat))
        self.assertIn("version 15", self.cli("--write", invalid=True))

    def test_previous_report_is_readable_but_cannot_qualify_new_delivery(self):
        self.remove_v14_fields()
        self.data.update(version=13)
        archived = runpy.run_path(str(SCRIPT))["render"](self.data, check_archive=True)
        for name, body in archived.items():
            (self.folder / name).write_text(body)
        self.cli("--check")
        self.cli("--check-reply", str(self.chat))
        self.assertNotIn("**What we learned**", self.chat.read_text())
        self.assertIn("version 15", self.cli("--check", "--links", "index.md", "--before-push",
                                            cwd=self.folder, invalid=True))

    def test_verified_local_record_required_before_push_and_updated_after(self):
        (self.folder / "index.md").write_text("[Run](state.md)")
        state = self.folder / "state.md"
        state.write_text("Short notes only.")
        args = ("--check", "--links", "index.md")
        def preflight(invalid=False):
            return self.cli(*args, "--before-push", cwd=self.folder, invalid=invalid)

        self.cli("--write")
        self.assertIn("link final-report.md", preflight(True))
        state.write_text("[Report](final-report.md)")
        self.assertIn("Verified local", preflight())
        final = (*args, "--reply", "deployed")
        self.assertIn("actual delivery", self.cli(*final, cwd=self.folder, invalid=True))
        self.chat.write_text("Just a brief recap")
        self.assertIn("stale chat.md", preflight(True))
        self.cli("--write")
        self.report.unlink()
        self.assertIn("final-report.md", preflight(True))
        self.cli("--write")
        original = self.data["closing"]
        self.data.update(delivery="pending", closing=dict(kind="targeted", reason="Waiting for results.",
                                                         prompt="Check delivery status."))
        self.assertIn("actual delivery", self.cli(*final, cwd=self.folder, invalid=True))
        self.data.update(delivery="deployed", release="C deployed and verified.", closing=original)
        self.assertIn("local delivery", preflight(True))
        self.assertIn("stale", self.cli(*final, cwd=self.folder, invalid=True))
        self.cli("--write")
        reply = self.cli(*final, cwd=self.folder)
        self.assertIn(self.data["brief"]["discovery"], reply)
        self.assertIn("What we learned", self.report.read_text())
        self.assertIn("Deployed and verified", reply)

    def test_version_twelve_retains_plain_architecture_advice(self):
        self.remove_v14_fields()
        self.data.update(version=12, closing=dict(kind="architecture", reason="Two clients differ.",
                                                prompt="Compare the two readers."))
        del self.data["forecasts"]
        archived = runpy.run_path(str(SCRIPT))["render"](self.data, check_archive=True)
        for name, body in archived.items():
            (self.folder / name).write_text(body)
        self.cli("--check")
        self.cli("--check-reply", str(self.chat))
        self.assertIn("> Compare the two readers.", self.chat.read_text())
        self.assertNotIn("Predictions and results", self.report.read_text())
        self.assertIn("version 15", self.cli("--write", invalid=True))

    def test_version_eleven_preserves_the_original_reports(self):
        self.remove_v14_fields()
        self.data.update(version=11)
        del self.data["forecasts"]
        for row in self.data["investigations"]:
            del row["workflow"]
        del self.data["secondary"]
        archived = runpy.run_path(str(SCRIPT))["render"](self.data, check_archive=True)
        for name, body in archived.items():
            (self.folder / name).write_text(body)
        self.cli("--check")
        self.cli("--check-reply", str(self.chat))
        self.assertNotIn("**Investigations**", self.chat.read_text())
        self.assertIn("version 15", self.cli("--write", invalid=True))

    def test_version_ten_keeps_its_original_evidence_and_field_set(self):
        self.remove_v14_fields()
        self.data.update(version=10)
        del self.data["forecasts"]
        for row in self.data["investigations"]:
            del row["workflow"]
        del self.data["secondary"]
        del self.data["incidents"], self.data["brief"]["scale"]
        self.data["inventory"].append(dict(workflow="Preview", coverage="shared", source="Replay",
                                           objective="Export", bottleneck="Layout", conditions="Cold runs",
                                           decision="Check each page."))
        archived = runpy.run_path(str(SCRIPT))["render"](self.data, check_archive=True)
        for name, body in archived.items():
            (self.folder / name).write_text(body)
        self.cli("--check")
        self.cli("--check-reply", str(self.chat))
        self.assertIn("version 15", self.cli("--write", invalid=True))

    def test_version_nine_remains_checkable_with_original_sharing_and_link_rules(self):
        self.remove_v14_fields()
        self.data.update(version=9)
        del self.data["forecasts"]
        for row in self.data["investigations"]:
            del row["workflow"]
        del self.data["secondary"]
        del self.data["incidents"], self.data["brief"]["scale"]
        del self.data["thresholds"], self.data["brief"]["validation"], self.data["brief"]["review"]
        self.data["inventory"].append(dict(workflow="Preview", coverage="shared", source="Replay",
                                           objective="Export", reason="Same replay."))
        archived = runpy.run_path(str(SCRIPT))["render"](self.data, check_archive=True)
        for name, body in archived.items():
            (self.folder / name).write_text(body)
        self.cli("--check")
        draft = self.folder / "draft.md"
        draft.write_text(archived["chat.md"].replace("(final-report.md)", "(/project/final-report.md)"))
        self.cli("--check-reply", str(draft))
        self.assertIn("version 15", self.cli("--write", invalid=True))

    def test_checked_reply_includes_every_section_and_only_verified_links(self):
        self.folder = self.folder / "Run (local)"
        self.folder.mkdir()
        (self.folder / "index.md").touch()
        (self.folder / "state.md").touch()
        chat = self.cli("--write")
        args = ("--check", "--links", "index.md", "--reply", "local")
        reply = self.cli(*args, cwd=self.folder)
        self.assertIn("Run%20%28local%29/final-report.md", reply)
        self.assertNotIn(str(self.folder), chat)
        draft = self.folder / "reply.md"
        for text in (chat, reply, reply.rstrip()):
            draft.write_text(text)
            self.cli("--check-reply", str(draft))
        for section in ("progress", "scale", "discovery", "validation", "review", "proof"):
            value = self.data["brief"][section]
            self.assertIn(value, reply)
            draft.write_text(reply.replace(value, ""))
            self.assertIn("entire checked reply", self.cli("--check-reply", str(draft), invalid=True))
        for text in (reply.replace("final-report.md", "other.md"),
                     reply.replace(self.data["rounds"][0]["takeaway"], "Done."),
                     reply.replace("### Codebase health", "Added advice.\n### Codebase health")):
            draft.write_text(text)
            self.cli("--check-reply", str(draft), invalid=True)
        (self.folder / "chat.md").write_text("A short recap.")
        self.assertIn("stale chat.md", self.cli(*args, cwd=self.folder, invalid=True))

    def test_link_check_rejects_escapes_and_never_follows_symlinks(self):
        (self.folder / "index.md").touch()
        (self.folder / "alias").symlink_to(self.folder.parent, target_is_directory=True)
        self.cli("--write")
        for target in ("../other", "%2e%2e/other", "alias/other", "/other"):
            (self.folder / "state.md").write_text(f"[Evidence]({target})")
            error = self.cli("--check", "--links", "index.md", cwd=self.folder, invalid=True)
            self.assertIn("state.md", error)
            self.assertNotIn("missing file", error)
        self.assertIn("requires --check", self.cli("--write", "--links", "index.md", invalid=True))

    def test_link_check_rejects_untrusted_record_paths(self):
        self.cli("--write")
        args = ("--check", "--links", "index.md")
        (self.folder / "index.md").touch()
        (self.folder / "state.md").symlink_to(self.folder / "index.md")
        self.assertIn("symlink", self.cli(*args, cwd=self.folder, invalid=True))
        nested = self.folder / "other"
        nested.mkdir()
        self.assertIn("report.json", self.cli(*args, cwd=nested, invalid=True))

    def test_prose_cannot_hide_a_broken_link_behind_history(self):
        self.cli("--write")
        (self.folder / "state.md").touch()
        index = self.folder / "index.md"
        index.write_text("Wrap in ``` fences. See [Proof](missing.md).\n"
                         "## History\n```sh\nold\n```\n")
        error = self.cli("--check", "--links", "index.md", cwd=self.folder, invalid=True)
        self.assertIn("missing.md", error)

    def test_preview_matches_saved_report_regardless_of_key_order(self):
        preview = self.cli()
        self.assertFalse(self.chat.exists())
        self.assertFalse(self.report.exists())
        self.assertFalse(self.proposal.exists())
        self.assertEqual(preview, self.cli("--write", raw=json.dumps(self.data, sort_keys=True)))
        self.assertEqual(preview, self.chat.read_text(encoding="utf-8"))
        full = self.report.read_text(encoding="utf-8")
        for path in (self.report, self.proposal):
            self.assertIn(f"]({path.name})", preview)
        self.assertLess(len(preview), len(full))
        advice = self.data["modernization"][0]["recommendation"]
        self.assertNotIn(advice, preview)
        self.assertIn(self.data["closing"]["reason"], preview)
        plan = self.proposal.read_text(encoding="utf-8")
        for key, value in self.data["modernization"][0].items():
            if key == "criteria":
                for criterion in value:
                    self.assertIn(criterion["source"], plan)
            elif key == "checks":
                for check in value:
                    self.assertIn(check["evidence"], plan)
            else:
                self.assertIn(value, plan)
        self.assertIn("**Local research** — complete", plan)
        self.assertIn("**Rollout decision**", plan)
        self.assertNotIn(self.data["modernization"][0]["approval"], preview)
        self.assertIn(self.data["modernization"][0]["approval"], full)
        evidence = self.data["investigations"][1]["evidence"]
        self.assertIn(evidence, full)
        self.assertNotIn(evidence, preview)
        for goal in self.data["goals"]:
            self.assertIn(goal["target"], full)
            self.assertEqual(goal["target"] in preview, goal["display"] == "chat")
        self.cli("--check")
        for path in (self.chat, self.report, self.proposal):
            with self.subTest(path=path.name):
                path.write_text("edited", encoding="utf-8")
                self.assertIn(path.name, self.cli("--check", invalid=True))
                self.cli("--write")

    def test_ordinary_run_and_retired_proposal(self):
        self.cli("--write")
        self.data.update(modernization=[], links="Records unavailable outside checkout.")
        self.assertIn("stale", self.cli("--check", invalid=True))
        self.assertIn("stale", self.cli("--write", invalid=True))
        self.proposal.rename(self.folder / "archived.md")
        self.data["history"][0]["measure"] = "Upload | export"
        self.assertNotIn("modernization.md", self.cli("--write"))
        self.assertIn("Upload &#124; export", self.report.read_text(encoding="utf-8"))
        self.assertFalse(self.proposal.exists())
        self.cli("--check")

    def test_read_only_preview_includes_plan_without_writes(self):
        result = subprocess.run([sys.executable, str(SCRIPT), "-"], cwd=self.folder,
                                input=json.dumps(self.data), capture_output=True,
                                text=True, encoding="utf-8", check=True)
        self.assertIn(self.data["modernization"][0]["rollback"], result.stdout)
        self.assertNotIn("](final-report.md)", result.stdout)
        self.assertEqual([], list(self.folder.iterdir()))

    def test_reject_incomplete_records_before_replacing_evidence(self):
        self.cli("--write")
        saved = self.report.read_bytes()
        for section in self.data:
            with self.subTest(section=section):
                bad = dict(self.data)
                del bad[section]
                self.assertIn(section, self.cli("--write", invalid=True, raw=json.dumps(bad)))
        self.assertIn("duplicate", self.cli(invalid=True, raw='{"goals":[],"goals":[]}'))
        for key in ("history", "goals", "health", "investigations"):
            with self.subTest(empty=key):
                self.assertIn(key, self.cli(invalid=True, raw=json.dumps({**self.data, key: []})))
        self.data["modernization"][0]["rollback"] = " "
        self.assertIn("rollback", self.cli("--write", invalid=True))
        self.assertEqual(saved, self.report.read_bytes())

    def test_scope_and_uncertainty(self):
        preview = self.cli()
        for area in self.data["health"]:
            self.assertIn(area["finding"], preview)
        self.data["health"] = self.data["health"][:1]
        self.assertIn("broad health", self.cli(invalid=True))
        self.data["brief"]["scope"] = "focused"
        self.data["health"][0].update(rating="unknown", trend="better")
        self.assertIn("previous", self.cli(invalid=True))
        self.data["health"][0]["previous"] = "Separate exports"
        self.assertIn("trend", self.cli(invalid=True))
        del self.data["health"][0]["previous"]
        self.data["health"][0]["trend"] = "unknown"
        self.assertIn("No comparison", self.cli())
        self.data["health"] *= 2
        self.assertIn("duplicate", self.cli(invalid=True))

    def test_health_change_needs_a_comparison(self):
        reliability = self.data["health"][-1]
        self.assertIn("→ Steady | All 100 exports matched", self.cli())
        reliability.update(trend="better", previous=reliability["finding"])
        self.assertIn("distinct previous", self.cli(invalid=True))
        reliability.update(previous="95 of 100 exports matched")
        self.cli("--write")
        self.assertIn("95 of 100 exports matched → All 100 exports matched", self.report.read_text())

    def test_explain_work_before_metrics_and_keep_reopening_condition(self):
        preview = self.cli("--write")
        impact = self.data["brief"]["impact"]
        for output in (preview, self.report.read_text()):
            self.assertLess(output.index(self.data["summary"]), output.index(impact))
            self.assertLess(output.index(impact), output.index(self.data["brief"]["progress"]))
            self.assertLess(output.index(impact), output.index("|"))
            self.assertEqual(output.count(self.data["reopen"]), 1)
        self.assertLess(preview.index(impact), preview.index("2 of 6"))
        draft = self.folder / "reply.md"
        draft.write_text(preview.replace(impact, ""))
        self.assertIn("summary", self.cli("--check-reply", str(draft), invalid=True))
        del self.data["brief"]["impact"]
        self.assertIn("impact", self.cli(invalid=True))

    def test_engineering_objective_is_independent_even_when_the_requirement_passes(self):
        goal = self.data["goals"][2]
        preview = self.cli("--write")
        self.assertIn("Requirements maintained", preview)
        self.assertIn("Aspirations open", preview)
        self.assertIn("Objective · " + goal["target"], preview)
        self.assertIn("Met · improved", preview)
        self.assertNotIn("Newly achieved", preview)
        for key in ("basis", "confidence", "potential", "test"):
            self.assertIn(goal[key], self.report.read_text())
            value = goal.pop(key)
            self.assertIn(key, self.cli(invalid=True))
            goal[key] = value
        goal.update(entry="unknown", observed="unclear", change="unknown", result="Missing trace",
                    status="unverified", gap="Unknown")
        self.assertIn("link the test", self.cli(invalid=True))
        goal["test"] = self.data["investigations"][1]["question"]
        preview = self.cli()
        self.assertIn("Unverified", preview)
        self.assertNotIn("Engineering objectives open", preview)
        self.assertNotIn("Newly achieved", preview)
        goal.update(entry="missed", observed="same", change="unchanged", result="8 s",
                    status="open", gap="0.8 s", target="≤7.2 s")
        self.assertIn("Engineering objectives open", self.cli())
        self.data["goals"].pop()
        self.assertIn("engineering objective", self.cli(invalid=True))

    def test_objective_needs_a_specific_result_and_workflow_evidence(self):
        goal = self.data["goals"][2]
        goal.update(target="Avoid extra work.", method="investigate")
        self.assertIn("specific objective", self.cli(invalid=True))
        goal.update(target="Faster preview", method="estimate")
        self.assertIn("numerical estimate", self.cli(invalid=True))
        goal.update(target="One layout rule", method="observable")
        self.assertIn("performance method", self.cli(invalid=True))
        goal.update(before="2", result="1")
        self.cli()
        self.data["goals"].append(dict(goal, name="Preview"))
        self.assertIn("duplicate objective evidence", self.cli(invalid=True))
        self.data["goals"].pop()
        goal.update(method="limit")
        self.assertIn("practical limit", self.cli(invalid=True))
        goal.update(status="practical limit", target="≤6 s", gap="1 s", before="8 s", result="7 s",
                    basis="Required serial writes alone take 7 s even with cached layouts.",
                    test="Confirm the hard rate bound with the smallest valid output.")
        self.assertIn("optimized investigation", self.cli(invalid=True))
        self.data["investigations"].append(dict(
            question=goal["test"], workflow="Export", outcome="optimized", next="settled", proof="bound",
            evidence="Seven mandatory writes, each occupying one second.",
            alternative="Even cached layout requires every write.",
            residual="0 s removable at the required rate.", reopen="If the rate changes.",
            decision="Keep the current schedule."))
        trial = self.data["investigations"][-1]
        self.assertIn("challenge", self.cli(invalid=True))
        trial.update(workflow="Preview", constraint="Every export must send seven distinct signed pages.",
                     challenge="Could a single package replace those writes?",
                     finding="The protocol requires a separate acknowledgement before each next page.")
        self.assertIn("this workflow", self.cli(invalid=True))
        trial.update(workflow="Export", challenge=trial["alternative"])
        self.assertIn("distinguish", self.cli(invalid=True))
        trial.update(challenge="Can pages be sent concurrently?")
        self.assertIn("practical limit", self.cli("--write"))
        self.assertIn(trial["finding"], self.report.read_text())
        self.data["investigations"].append(dict(workflow="Export", question="Change protocol?",
            outcome="approval needed", next="permission", evidence="Reader change.", decision="Seek approval."))
        self.assertIn("pending alternative", self.cli(invalid=True))
        self.data["investigations"].pop()
        trial.clear()
        trial.update(question=goal["test"], workflow="Export", outcome="rejected", next="settled",
                     evidence="Concurrent writes failed.", decision="Keep serial writes.")
        self.assertIn("counterexample", self.cli(invalid=True))
        trial.update(counterexample="Page two arrived first.", remaining="Consider delta updates.")
        self.assertIn("optimized investigation", self.cli(invalid=True))
        goal.update(method="estimate", status="open")
        self.assertIn("link the test", self.cli(invalid=True))

    def test_decisions_count_once_and_rejections_do_not_hide_deferred_work(self):
        trials = self.data["investigations"]
        trials.append(dict(workflow="Export", question="Batch writes?", evidence="Order changed.", decision="Keep order.",
                           counterexample="Page two arrived first.", remaining="Test a different reader.",
                           outcome="rejected", next="settled"))
        trials.append(dict(workflow="Export", question="Replace reader?", evidence="Format change.", decision="Seek approval.",
                           outcome="approval needed", next="permission"))
        self.data.update(closing=dict(kind="targeted", reason="Format change needs approval.",
                                      prompt="Check rollout options before replacing the reader."))
        chat = self.cli("--write")
        counts = "4 opportunities · 1 implemented · 1 rejected · 1 deferred · 1 closed after research"
        self.assertIn(counts, chat)
        self.assertIn(counts, self.report.read_text())
        trials.append(dict(trials[-1], question="  REPLACE READER?  "))
        self.assertIn("duplicate investigation", self.cli(invalid=True))

    def test_secondary_results_follow_history_and_remain_in_reply(self):
        row = self.data["history"][-1]
        chat = self.cli("--write")
        display = f"{row['measure']} {row['entry']} → {row['final']} ({row['impact']})"
        self.assertIn(display, chat)
        self.assertIn(display, self.report.read_text())
        draft = self.folder / "draft.md"
        draft.write_text(chat.replace(display, ""))
        self.cli("--check-reply", str(draft), invalid=True)
        selection = self.data["secondary"]
        selection["measures"] = ["Missing"]
        self.assertIn("history row", self.cli(invalid=True))
        selection["measures"] = [r["measure"] for r in self.data["history"]]
        self.assertIn("at most two", self.cli(invalid=True))
        selection["measures"] = []
        selection["reason"] = "All changes already shown."
        self.assertNotIn("**Other results**", self.cli("--write"))
        self.assertIn(selection["reason"], self.report.read_text())

    def test_unresolved_estimate_needs_a_linked_test_and_useful_advice(self):
        goal = self.data["goals"][2]
        question = "Can a second reader avoid the rewrite without losing links?"
        goal.update(method="investigate", test=question, status="unverified", result="7 s",
                    target="Isolate catalog rewrite cost", entry="unknown", observed="unclear",
                    change="unknown", display="detail", gap="Unknown")
        self.assertIn("link the test", self.cli(invalid=True))
        trial = self.data["investigations"][1]
        trial.pop("diagnostic")
        trial.update(question=question, outcome="blocked", next="blocked",
                     evidence="Older client unavailable.", decision="Obtain an archived reader.")
        self.assertIn("unfinished work", self.cli(invalid=True))
        self.data["closing"] = dict(kind="targeted", reason="A missing old client prevents comparison.",
                                    prompt="Test the saved catalog against the old client once available.")
        preview = self.cli("--write")
        self.assertIn(question, preview)
        self.assertIn("Focused investigation warranted", preview)
        self.assertIn("Requirements maintained", preview)
        draft = self.folder / "draft.md"
        draft.write_text(preview.replace(question, ""))
        self.assertIn("investigation", self.cli("--check-reply", str(draft), invalid=True))
        trial.update(outcome="improving", next="available")
        self.assertIn("unfinished investigation", self.cli(invalid=True))
        trial.update(outcome="research exhausted", next="answered", diagnostic="Compare saved links",
                     evidence="Both supported clients lost links.", decision="No compatible reader.")
        self.data["closing"] = dict(kind="none", reason="All supported readers lost links.")
        self.assertIn("No further action", self.cli())

    def test_unlinked_outstanding_work_prevents_no_action(self):
        trial = self.data["investigations"][0]
        for outcome, step in (("approval needed", "permission"), ("blocked", "blocked")):
            trial.update(outcome=outcome, next=step)
            self.assertIn("unfinished work", self.cli(invalid=True))
        self.data["closing"] = dict(kind="targeted", reason="Missing client fixture.",
                                    prompt="Inspect compatibility when the client fixture returns.")
        preview = self.cli()
        self.assertIn("Investigation open", preview)
        self.assertIn(trial["question"], preview)

    def test_predictions_are_checked_separately_from_goals(self):
        forecast = self.data["forecasts"].pop()
        self.assertIn("check the forecast for Export", self.cli(invalid=True))
        self.data["forecasts"].append(forecast)
        forecast.update(workflow="Another export")
        self.assertIn("link each forecast", self.cli(invalid=True))
        forecast.update(workflow="Export", evidence="No samples yet.")
        self.assertIn("measured result", self.cli(invalid=True))
        forecast.update(outcome="pending", adjustment="Wait for ordinary hosted exports.")
        self.cli("--write")
        self.assertIn("No samples yet.", self.report.read_text())
        forecast.update(prediction="6.2 s at entry", outcome="worse", evidence="Ten exports took 7 s each.",
                        adjustment="Include the catalog rewrite next time.")
        preview = self.cli("--write")
        self.assertEqual(preview.count("**Forecast check**"), 1)
        self.assertNotIn("**Estimate check**", preview)
        self.assertIn("Expected 6.2 s at entry.", preview)
        self.assertIn(forecast["adjustment"], preview)
        self.assertIn("Competing estimates", self.report.read_text())
        self.cli("--check-reply", str(self.chat))

    def test_independent_estimates_survive_the_summary(self):
        comparison = self.data["comparisons"][0]
        preview = self.cli("--write")
        for value in comparison.values():
            self.assertIn(value, self.report.read_text())
        for field in ("assumption", "evidence", "conclusion"):
            self.assertIn(comparison[field], preview)
        draft = self.folder / "reply.md"
        draft.write_text(preview.replace(comparison["conclusion"], ""))
        self.assertIn("estimate check", self.cli("--check-reply", str(draft), invalid=True))
        comparison.update(workflow="Different endpoint")
        self.assertIn("link each comparison", self.cli(invalid=True))
        self.data["comparisons"] = []
        self.assertNotIn("Estimate check", self.cli())

    def test_raw_duplication_counts_cannot_explain_health(self):
        row = next(h for h in self.data["health"] if h["area"] == "Duplication")
        for finding in ("12,345 repeated tokens", "Duplicated tokens fell from 900 to 700",
                        "3.2% duplicated lines across 4 files"):
            row.update(finding=finding)
            self.assertIn("maintenance decision", self.cli(invalid=True))
        row.update(finding="One shared layout rule prevents inconsistent previews")
        self.assertIn(row["finding"], self.cli())

    def test_current_pass_credit_depends_on_entry(self):
        self.data["goals"][2]["display"] = "detail"
        goal = self.data["goals"][0]
        goal.update(display="chat", change="unchanged", before="7 s", observed="same")
        preview = self.cli()
        self.assertIn("7 s → 7 s", preview)
        self.assertIn("Maintained", preview)
        self.assertNotIn("Newly achieved", preview)
        goal.update(change="improved")
        self.assertIn("distinct measurements", self.cli(invalid=True))
        goal.update(entry="missed", before="10 s", change="unchanged", observed="better")
        self.assertIn("verified improvement", self.cli(invalid=True))
        goal.update(change="improved")
        self.assertIn("Newly achieved", self.cli())
        goal.update(entry="unknown", before="First observation", change="unknown", observed="unclear")
        self.assertIn("Met · no comparison", self.cli())
        goal.update(change="improved")
        self.assertIn("entry", self.cli(invalid=True))

    def test_possible_regression_is_visible_even_when_passing(self):
        goal = self.data["goals"][0]
        goal.update(before="6 s", change="possible regression", observed="worse")
        preview = self.cli()
        self.assertIn("Possible regression · met", preview)
        self.assertIn("6 s → 7 s", preview)
        goal.update(change="regressed")
        self.assertIn("unresolved", self.cli(invalid=True))

    def test_stretch_progress_is_distinct_from_achieving_target(self):
        goal = self.data["goals"][1]
        goal.update(status="improving")
        self.assertIn("Improved · unmet", self.cli())
        goal.update(status="open", change="unchanged", before="7 s", observed="same")
        self.assertIn("Unchanged · unmet", self.cli())
        goal.update(change="unknown")
        self.assertIn("Unmet", self.cli())
        goal.update(entry="met", before="5 s")
        self.assertIn("previously met", self.cli(invalid=True))

    def test_ticket_does_not_settle_an_available_test(self):
        trial = self.data["investigations"][0]
        trial.update(decision="Filed a ticket for a local replay", next="available")
        for outcome in ("achieved", "blocked", "approval needed"):
            trial.update(outcome=outcome)
            self.assertIn("unfinished investigation", self.cli(invalid=True))
        trial.update(outcome="improving", next="limit")
        self.assertIn("unfinished investigation", self.cli(invalid=True))
        self.data.update(delivery="paused", closing={
            "kind": "rerun", "reason": "The limit interrupted the replay.",
            "prompt": "Resume the assessment at the offline replay with a renewed budget."})
        self.cli("--write")
        report = self.report.read_text(encoding="utf-8")
        self.assertIn(trial["decision"], report)
        self.assertIn("Test pending | Limit reached", report)

    def recovery_example(self):
        guide = GUIDE.read_text(encoding="utf-8")
        recovery = json.loads(guide.split("```json\n")[2].split("```")[0])
        self.data["recovery"] = [recovery]
        self.data["closing"] = {"kind": "blocker", "reason": "The release check failed.",
                                "prerequisite": recovery["next"]}
        return recovery

    def test_reply_preserves_labels_order_and_qualifiers(self):
        self.data["goals"][0].update(display="chat")
        self.data["goals"][1].update(change="unknown", observed="worse", result="9 s (one trial)")
        preview = self.cli("--write")
        draft = self.folder / "reply.md"
        draft.write_text(preview)
        self.assertEqual(self.cli("--check-reply", str(draft)), "")
        for altered in (preview.replace("Maintained · improved", "Passed"),
                        preview.replace(" · worse sample, inconclusive", ""),
                        preview.replace("9 s (one trial)", "9 s"),
                        preview.replace("| --- | --- | --- | --- |", "| --- | --- | --- | --- |\n", 1),
                        preview.split("### Codebase health")[0]):
            draft.write_text(altered)
            self.assertIn("reply tables differ", self.cli("--check-reply", str(draft), invalid=True))
        self.assertEqual(self.chat.read_text(), preview)

    def test_diagnosis_is_distinct_from_qualification(self):
        self.data.update(delivery="held")
        self.data["goals"][0].update(status="open", change="unknown", observed="worse",
                                      result="11 s after restart")
        self.assertIn("recovery", self.cli(invalid=True))
        case = self.recovery_example()
        self.cli("--write")
        report = self.report.read_text()
        self.assertIn(case["failure"], report)
        self.assertIn(case["probes"][1]["result"], report)
        case.update(gate="Something else")
        self.assertIn("missing unresolved", self.cli(invalid=True))
        case.update(gate="Export", state="resolved", next="Warm check passed")
        self.assertIn("unresolved", self.cli(invalid=True))
        case.update(state="exhausted", probes=[])
        self.assertIn("diagnostic evidence", self.cli(invalid=True))
        case.update(state="permission", finding="Access to the queue trace needs an administrator.")
        self.cli("--write")
        self.cli("--check")

    def test_capture_repair_after_two_probes_does_not_qualify_release(self):
        case = self.recovery_example()
        repair = case.pop("repair")
        self.data.update(delivery="held")
        self.cli("--write")  # Earlier records without a repair still work.
        case.update(state="repairable")
        self.assertIn("pending", self.cli(invalid=True))
        self.data.update(delivery="pending")
        self.cli()
        case.update(repair=repair)
        self.assertIn("already", self.cli(invalid=True))
        case.update(state="exhausted")
        self.data["recovery"].append(dict(
            gate="Publish", failure="Export timed out", probes=[], state="blocked",
            finding="See Export for the shared delay.", next="Recheck after Export qualifies."))
        self.data.update(delivery="held")
        self.cli("--write")
        report = self.report.read_text()
        self.assertEqual(report.count(repair), 1)
        self.assertIn(case["failure"], report)
        self.data.update(delivery="local")
        self.assertIn("unresolved release blocker", self.cli(invalid=True))
        self.data.update(delivery="held")
        case.update(repair=[repair, repair])
        self.assertIn("repair", self.cli(invalid=True))

    def test_failed_goals_need_unambiguous_recovery(self):
        self.data.update(delivery="held")
        for goal in self.data["goals"]:
            goal.update(status="regressed", change="regressed", result="15 s", observed="worse")
        self.recovery_example()
        self.assertEqual(self.cli().count("🔴 Regressed"), 3)
        self.data["goals"][1].update(result="16 s")
        self.assertIn("distinguish failed goals", self.cli(invalid=True))
        self.data["goals"][1].update(name="Second workload")
        self.assertIn("Second workload", self.cli(invalid=True))

    def test_recovery_budget_and_unfinished_work(self):
        case = self.recovery_example()
        self.assertIn("unresolved release blocker", self.cli(invalid=True))
        self.data.update(delivery="held")
        probes = case["probes"]
        probes.append(dict(hypothesis="Cache", test="Inspect misses", result="No misses"))
        self.assertIn("at most two", self.cli(invalid=True))
        probes.pop()
        duplicate = {key: value.upper() for key, value in probes[0].items()}
        case.update(probes=[probes[0], duplicate])
        self.assertIn("distinct", self.cli(invalid=True))
        case.update(probes=probes[:1], state="available")
        self.assertIn("continue available", self.cli(invalid=True))
        self.data.update(delivery="pending")
        self.cli()
        case.update(state="limit")
        self.assertIn("pause", self.cli(invalid=True))
        self.data.update(delivery="paused")
        self.cli()
        case.update(state="resolved", finding="Restored prior test setup after finding a fixture error.",
                    next="Original check on final revision passed at 7 s.")
        self.data.update(delivery="local")
        self.cli("--write")
        self.assertIn(case["next"], self.report.read_text())

    def test_regressions_cannot_be_hidden(self):
        self.data["delivery"] = "held"
        self.data["goals"][2]["display"] = "detail"
        goal = self.data["goals"][1]
        goal.update(display="detail")
        self.assertIn("at least one goal", self.cli(invalid=True))
        goal.update(status="regressed", change="regressed", result="15 s", observed="worse")
        self.recovery_example()
        preview = self.cli()
        self.assertIn("15 s", preview)
        self.assertIn("🔴 Regressed", preview)
        self.assertNotIn("Requirements maintained", preview)
        self.data["delivery"] = "pushed"
        self.assertIn("unresolved", self.cli(invalid=True))

    def test_verified_architecture_is_visible_without_any_experiment(self):
        self.data["activity"]["experiments"] = []
        change = self.data["activity"]["architecture"][0]
        preview = self.cli("--write")
        self.assertIn("0 architectural experiments · 1 architectural change", preview)
        self.assertIn(change["evidence"], self.report.read_text())
        draft = self.folder / "reply.md"
        draft.write_text(preview.replace(change["effect"], ""))
        self.assertIn("architecture", self.cli("--check-reply", str(draft), invalid=True))
        self.data["activity"]["checkpoints"] = []
        self.assertIn("verified checkpoint", self.cli(invalid=True))
        self.data["delivery"] = "no-change"
        self.assertIn("retained architecture", self.cli(invalid=True))

    def test_activity_counts_are_independent_of_rounds_and_health_keeps_why(self):
        self.data["activity"]["checkpoints"] += ["D", "E"]
        preview = self.cli("--write")
        self.assertIn("2 of 6 rounds used · 3 verified checkpoints · 1 architectural experiment", preview)
        self.assertIn("| Why |", preview)
        for item in self.data["health"]:
            self.assertIn(f"| {item['finding']} |", preview)
        self.assertIn("Mixed catalog formats", self.report.read_text(encoding="utf-8"))
        self.data["activity"]["experiments"] *= 2
        self.assertIn("duplicate", self.cli(invalid=True))
        for goal in self.data["goals"]:
            goal["direction"] = "Retest with a missing page."
        self.data.update(delivery="assessment", activity={"checkpoints": [], "experiments": [], "maintenance": [], "architecture": []})
        self.assertIn("implemented opportunities", self.cli(invalid=True))
        self.data["investigations"].pop(0)
        preview = self.cli()
        self.assertIn("Autonomous assessment", preview)
        self.assertNotIn("0 verified checkpoints", preview)
        self.assertNotIn("0 architectural experiments", preview)

    def test_open_local_experiment_cannot_be_deferred_by_a_proposal(self):
        plan = self.data["modernization"][0]
        pending = {"test":"Retry interrupted writes", "state":"available", "evidence":"Replay exists"}
        plan["criteria"].append({"test": pending["test"], "source": "Recovery review"})
        plan["checks"].append(pending)
        self.data["activity"]["architecture"] = []
        for delivery in ("local", "no-change", "pushed", "deployed"):
            self.data["delivery"] = delivery
            self.assertIn("unfinished local", self.cli(invalid=True))
        self.data.update(delivery="paused", closing={
            "kind": "targeted", "reason": "The interrupted write test remains.",
            "prompt": "Investigate interrupted writes in the replay without changing data."})
        self.assertNotIn(plan["approval"], self.cli())
        pending.update(state="blocked", evidence="Missing client fixture")
        preview = self.cli("--write")
        self.assertIn("Local testing is blocked", self.report.read_text())
        self.assertNotIn(plan["approval"], preview)
        self.assertIn("**Local research** — blocked", self.proposal.read_text())
        plan.update(boundary="")
        self.assertIn("boundary", self.cli(invalid=True))

    def test_proposal_must_address_local_checks_and_continuation(self):
        plan = self.data["modernization"][0]
        restricted = plan["checks"][-1]
        checks = plan["checks"]
        plan["checks"] = [restricted]
        self.assertIn("local feasibility", self.cli(invalid=True))
        plan["checks"] = []
        self.assertIn("checks", self.cli(invalid=True))
        plan["checks"] = checks + [checks[0]]
        self.assertIn("duplicate research", self.cli(invalid=True))
        plan["checks"] = checks
        checks[0]["state"] = "later"
        self.assertIn("check state", self.cli(invalid=True))
        checks[0].update(state="settled", evidence="Prior replay still applies at B.")
        plan["continuation"] = ""
        self.assertIn("continuation", self.cli(invalid=True))
        plan["continuation"] = "Resume after reader adoption, using the B replay."
        self.cli("--write")
        self.assertIn(plan["continuation"], self.proposal.read_text())

    def test_upkeep_and_experiments_stay_separate_from_verified_progress(self):
        activity = self.data["activity"]
        activity["maintenance"].append("Pinned the test threshold.")
        experiment = activity["experiments"][0]
        experiment.update(result="Prototype saved 2 s but lost links.", disposition="discarded")
        preview = self.cli("--write")
        self.assertIn("2 of 6 rounds", preview)
        self.assertIn("**Maintenance**", preview)
        self.assertIn(activity["maintenance"][-1], preview)
        self.assertIn("Discarded experiment", preview)
        self.assertEqual(preview.count(experiment["result"]), 1)
        self.assertIn("8 s → 7 s", preview)
        self.assertIn("Improved · constrained", preview)
        self.assertNotIn(experiment["result"], self.report.read_text().split("### Codebase health")[0])
        experiment["disposition"] = "retained"
        self.assertNotIn(experiment["result"], self.cli())
        experiment["disposition"] = "planned"
        self.assertIn("disposition", self.cli(invalid=True))

    def test_independent_inventory_detects_unreported_or_uncited_work(self):
        plan = self.data["modernization"][0]
        missing = plan["checks"].pop()
        error = self.cli(invalid=True)
        self.assertIn("missing checks", error)
        self.assertIn(missing["test"], error)
        plan["checks"].append(missing)
        source = plan["criteria"].pop()
        self.assertIn("unaudited tests", self.cli(invalid=True))
        plan["criteria"].extend([source, source])
        self.assertIn("duplicate audit criterion", self.cli(invalid=True))

    def test_failed_compatibility_needs_a_distinct_local_response(self):
        checks = self.data["modernization"][0]["checks"]
        broken = checks[1]
        remedy = broken.pop("alternative")
        self.assertIn("alternative", self.cli(invalid=True))
        restricted = next(c["test"] for c in checks if c["state"] == "restricted")
        for reference in ("Unknown", broken["test"], restricted):
            broken.update(alternative=reference)
            self.assertIn("local alternative", self.cli(invalid=True))
        broken.update(alternative=remedy)
        checks[2].update(state="available")
        self.assertIn("unfinished local", self.cli(invalid=True))
        checks[2].update(state="failed", evidence="Rollback still lost two links.")
        self.cli("--write")
        self.assertIn(remedy, self.proposal.read_text())

    def test_exhaustion_requires_a_specific_diagnostic_and_reason(self):
        trial = self.data["investigations"][0]
        trial.update(outcome="research exhausted", next="settled")
        self.assertIn("diagnostic", self.cli(invalid=True))
        trial.update(diagnostic="Repeat after a fresh start")
        for step in ("available", "blocked", "limit", "permission", "settled"):
            trial.update(next=step)
            self.assertIn("exhausted diagnostic", self.cli(invalid=True))
        trial.update(next="answered", evidence="Repeated fresh starts gave the same trace.",
                     decision="The startup trace already covers the same revision and inputs.")
        self.cli("--write")
        self.assertIn(trial["diagnostic"], self.report.read_text())
        self.assertIn("Already answered", self.report.read_text())

    def test_inconclusive_slow_sample_is_visible_independent_of_target(self):
        required, stretch = self.data["goals"][:2]
        for goal in (required, stretch):
            goal.update(before="6.8 s", result="7 s (one pair)", observed="worse",
                        change="unknown", display="detail")
        stretch.update(status="open")
        preview = self.cli()
        self.assertIn("Met · worse sample, inconclusive", preview)
        self.assertIn("Unmet · worse sample, inconclusive", preview)
        self.assertIn("7 s (one pair)", preview)
        self.assertNotIn("Requirements maintained", preview)
        self.assertNotIn("🔴 Regressed", preview)
        stretch.update(change="improved")
        self.assertIn("direction", self.cli(invalid=True))

    def test_shared_timing_message_preserves_all_values_and_distinct_risks(self):
        required, stretch = self.data["goals"][:2]
        for goal in (required, stretch):
            goal.update(before="6 s", change="unknown", observed="worse", display="timing")
        stretch.update(status="open")
        self.assertIn("timing", self.cli(invalid=True))
        note = "One pair per workflow. A second export reversed the result."
        self.data["brief"]["timing"] = note
        self.data["inventory"].append(dict(workflow="Preview", source="Release checks",
                                           coverage="check only", reason="Validation sample only"))
        self.data["goals"].append(dict(required, name="Preview", display="detail",
                                        change="possible regression", result="8 s"))
        preview = self.cli("--write")
        self.assertEqual(preview.count(note), 1)
        self.assertEqual(preview.count("6 s → 7 s"), 2)
        self.assertIn("Met †", preview)
        self.assertIn("Open †", preview)
        self.assertIn("Possible regression · met", preview)
        self.assertIn("6 s → 8 s", preview)
        self.assertEqual(self.report.read_text().count("worse sample, inconclusive"), 2)
        self.assertIn(note, self.report.read_text())
        self.data["goals"][1] = dict(stretch, status="constrained")
        preview = self.cli("--write")
        self.assertIn("Constrained †", preview)
        self.assertIn("Constrained · worse sample, inconclusive", self.report.read_text())
        draft = self.folder / "reply.md"
        draft.write_text(preview.replace(note, ""))
        self.assertIn("timing note", self.cli("--check-reply", str(draft), invalid=True))
        for values in (dict(change="possible regression"), dict(change="regressed"),
                       dict(entry="met"), dict(status="unverified"), dict(kind="required", name="Other")):
            with self.subTest(values=values):
                self.data["goals"][1] = dict(stretch, **values)
                self.assertIn("only group", self.cli(invalid=True))
        self.data["goals"][1] = dict(stretch, display="chat")
        self.assertIn("multiple", self.cli(invalid=True))

    def test_deferred_design_cannot_disappear_or_end_with_no_action(self):
        row = self.data["deferred"].pop()
        self.assertIn("design disposition", self.cli(invalid=True))
        self.data["deferred"] = [row, row]
        self.assertIn("duplicate deferred", self.cli(invalid=True))
        self.data["deferred"].pop()
        for route in ("study", "decision", "blocked"):
            row.update(route=route)
            self.assertIn("unfinished work", self.cli(invalid=True))
        row.update(route="settled")
        self.cli("--write")
        self.assertIn(row["next"], self.report.read_text())
        self.data["closing"].update(kind="design", prompt="Compare design options.")
        self.assertIn("routed to study", self.cli(invalid=True))

    def test_design_followup_offers_a_read_only_command_without_a_rollout_plan(self):
        self.data["deferred"][0].update(route="study")
        question = "Compare keeping the queue with generating pages on demand for older readers."
        self.data.update(modernization=[], closing=dict(kind="design", reason="The workload changed.",
                                                       prompt=question))
        preview = self.cli("--write")
        command = "> $streamline --architecture " + question
        self.assertEqual(preview.count(command), 1)
        self.assertIn(command, self.report.read_text())
        self.cli("--check-reply", str(self.chat))
        for prefix in ("$streamline --architecture ", "$full-send ", "$full-stop ", "Full Send "):
            self.data["closing"]["prompt"] = prefix + question
            self.assertIn("question only", self.cli(invalid=True))

    def test_advice_is_independent_of_proposals_and_survives_link_changes(self):
        self.data.update(rounds=self.data["rounds"][:1])
        preview = self.cli()
        self.assertIn("Why I stopped after 1 round", preview)
        self.assertIn("No further action", preview)
        self.assertNotIn("\n> ", preview)
        self.data["closing"]["prompt"] = "Try an upgrade."
        self.assertIn("unexpected", self.cli(invalid=True))
        self.data["closing"] = {"kind": "architecture", "reason": "The rollout risks broken links."}
        self.assertIn("prompt", self.cli(invalid=True))
        self.data["deferred"][0].update(route="decision")
        self.data["closing"]["prompt"] = "Compare upgrade options without changing any clients."
        preview = self.cli("--write")
        closing = preview.split("### What I’d do next")[1].split("[Full report]")[0]
        self.assertIn(closing, self.report.read_text())
        self.assertIn(self.data["closing"]["prompt"], closing)
        self.assertNotIn("$streamline --architecture", closing)
        self.assertGreater(preview.index(closing), preview.index(self.data["brief"]["proof"]))
        draft = self.folder / "draft.md"
        draft.write_text(preview)
        self.cli("--check-reply", str(draft))
        for altered in (preview.replace(closing, ""), preview.replace(self.data["decision"], ""),
                        preview.replace("without changing", "and update"),
                        preview.replace("clients.\n\n[Full", "clients. Deploy now.\n\n[Full"),
                        preview.replace("[Full report]", "Deploy anyway.\n\n[Full report]"),
                        preview.split("[Full report]")[0]):
            draft.write_text(altered)
            self.cli("--check-reply", str(draft), invalid=True)
        self.data.update(modernization=[])
        self.assertIn("proposal", self.cli(invalid=True))

    def test_blocker_precedes_optional_advice(self):
        self.data.update(delivery="held")
        case = self.recovery_example()
        for kind in ("none", "rerun", "targeted", "design", "architecture"):
            self.data["closing"]["kind"] = kind
            self.assertIn("blocker first", self.cli(invalid=True))
        self.data["closing"]["kind"] = "blocker"
        preview = self.cli()
        self.assertIn(case["next"], preview)
        self.assertNotIn(self.data["modernization"][0]["recommendation"], preview)
        self.data["closing"]["prompt"] = "Proceed anyway."
        self.assertIn("unexpected", self.cli(invalid=True))

    def test_open_work_cannot_end_with_no_action(self):
        self.data.update(delivery="paused", verdict="continue")
        self.assertIn("unfinished work", self.cli(invalid=True))
        self.data.update(closing={"kind": "rerun", "reason": "The review was interrupted."})
        self.assertIn("prompt", self.cli(invalid=True))
        self.data["closing"]["prompt"] = "Resume the review after renewing the time budget."
        self.assertIn("Why I paused after 2 rounds", self.cli())

    def test_round_limits_and_fresh_search_evidence(self):
        rounds = self.data["rounds"]
        for effort, bound in (("standard", 1), ("deep", 3), ("autonomous", 6)):
            with self.subTest(effort=effort):
                self.data.update(effort=effort, rounds=rounds[:1] * bound)
                self.cli()
                self.data["rounds"].append(rounds[-1])
                self.assertIn("exceed", self.cli(invalid=True))
        self.data.update(rounds=rounds, ceiling=2)
        preview = self.cli("--write")
        for entry in rounds:
            self.assertIn(entry["takeaway"], preview)
            self.assertIn(entry["search"], self.report.read_text(encoding="utf-8"))
            self.assertNotIn(entry["search"], preview)
        for limit in (True, 0, 1, "unlimited"):
            self.data["ceiling"] = limit
            self.assertIn("ceiling", self.cli(invalid=True))
        self.data.update(ceiling="default", rounds=[])
        self.assertIn("rounds", self.cli(invalid=True))

    def test_active_investigation_prevents_completion_even_after_stop_vote(self):
        trial = self.data["investigations"][0]
        trial.update(outcome="improving", next="available")
        self.data["activity"]["architecture"] = []
        for delivery in ("local", "no-change", "pushed", "deployed"):
            self.data.update(delivery=delivery)
            self.assertIn("unfinished", self.cli(invalid=True))
        for goal in self.data["goals"]:
            goal["direction"] = "Retest with a missing page."
        self.data.update(delivery="assessment", closing={
            "kind": "targeted", "reason": "Only the export replay remains.",
            "prompt": "Assess the offline export replay for bottlenecks without edits."})
        self.data["activity"]["checkpoints"] = []
        self.data["activity"]["architecture"] = []
        self.assertIn("Assessment in progress", self.cli())
        for goal in self.data["goals"]:
            del goal["direction"]
        self.data.update(delivery="paused", verdict="continue",
                         decision="Time limit reached. Next test the offline replay.")
        preview = self.cli("--write")
        self.assertIn("Paused", preview)
        self.assertIn(self.data["decision"], preview)
        self.cli("--check")
        trial["outcome"] = "finished somehow"
        self.assertIn("outcome", self.cli(invalid=True))

    def test_early_stop_needs_no_extra_rounds_or_release(self):
        self.data.update(delivery="no-change", rounds=self.data["rounds"][:1],
                         modernization=[], investigations=self.data["investigations"][:1])
        self.data["activity"]["architecture"] = []
        trial = self.data["investigations"][0]
        trial["outcome"] = "optimized"
        self.assertIn("residual", self.cli(invalid=True))
        trial.update(proof="bound", alternative="Skip layout cache hits.",
                     residual="Unknown, see round 2.", reopen="When page count doubles.", workflow="Export",
                     constraint="Only the hit path can change in this fixed pipeline.",
                     challenge="Could skipping the pipeline remove more time?",
                     finding="The caller requires validation on every hit and miss.")
        self.assertIn("quantify", self.cli(invalid=True))
        trial.update(evidence="All cache hits together took 2 ms in 10 matched traces.",
                     residual="≤2 ms per export.")
        self.data["goals"][2].update(method="limit", test=trial["question"], status="practical limit")
        self.cli("--write")
        self.assertIn("1 of 6", self.report.read_text(encoding="utf-8"))
        self.data["verdict"] = "continue"
        self.assertIn("review", self.cli(invalid=True))
        self.data.update(delivery="local", verdict="pending")
        self.assertIn("review", self.cli(invalid=True))

    def test_stretch_miss_allows_delivery_but_required_failure_blocks_it(self):
        self.data.update(delivery="deployed", release="C deployed and verified")
        self.cli()
        self.data["verdict"] = "continue"
        self.assertIn("review", self.cli(invalid=True))
        self.data["verdict"] = "stop"
        self.data["goals"][0].update(status="unverified", result="No sample", gap="Unknown", change="unknown")
        self.assertIn("unresolved", self.cli(invalid=True))
        self.data.update(delivery="held", release="Missing required proof")
        self.recovery_example()
        self.assertIn("🔴 Unverified", self.cli())


if __name__ == "__main__":
    unittest.main()
