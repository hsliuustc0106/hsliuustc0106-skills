"""Offline eligibility and packaging checks; not reviewer-accuracy estimates."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SKILL = ROOT / "skills/repository-maintenance/references/projects/router"
SPEC = importlib.util.spec_from_file_location("router_daily", SKILL / "scripts/select_daily.py")
daily = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(daily)


def pr(number=30, labels=None, head="a" * 40):
    value = {"number": number, "labels": ["high priority", "ready"] if labels is None else labels,
             "head": head, "state": "open", "new_commits_verified": True,
             "created_at": "2020-01-01", "ever_reviewed": True,
             "draft": True, "author_is_reviewer": True}
    value["current"] = {key: copy.deepcopy(value[key]) for key in ("head", "state", "labels")}
    return value


def snapshot():
    return {"repository": daily.REPOSITORY, "day": "2026-10-07",
            "labels_complete": True, "prs_complete": True, "checkpoint_complete": True,
            "baseline_confirmed": True, "label_pages": [["high priority"], ["ready"]],
            "pr_pages": [[pr()]], "delivered": []}


def delivered(number=30, head="a" * 40, policy=daily.POLICY, day="2026-10-06", repo=daily.REPOSITORY):
    return {"repository": repo, "number": number, "head": head, "policy": policy, "day": day}


class SelectionTests(unittest.TestCase):
    def test_old_previously_reviewed_own_draft_with_new_commit_remains_eligible(self):
        self.assertEqual([x["number"] for x in daily.select(snapshot())["selected"]], [30])

    def test_ready_on_later_catalog_page_is_required(self):
        value = snapshot(); value["pr_pages"] = [[pr(labels=["high priority"])]]
        self.assertFalse(daily.select(value)["selected"])

    def test_absent_ready_falls_back_to_high_priority(self):
        value = snapshot(); value["label_pages"] = [["high priority"]]
        value["pr_pages"] = [[pr(labels=["high priority"])]]
        self.assertEqual(len(daily.select(value)["selected"]), 1)

    def test_ready_alone_is_ineligible(self):
        value = snapshot(); value["pr_pages"] = [[pr(labels=["ready"])]]
        self.assertFalse(daily.select(value)["selected"])

    def test_exact_label_spelling(self):
        for alternate in ("high-priority", "High Priority"):
            value = snapshot(); value["label_pages"] = [[alternate, "ready"]]
            value["pr_pages"] = [[pr(labels=[alternate, "ready"])]]
            self.assertFalse(daily.select(value)["selected"])

    def test_empty_catalog_and_empty_pr_page_are_known_empty(self):
        value = snapshot(); value["label_pages"] = [[]]; value["pr_pages"] = [[]]
        self.assertEqual(daily.select(value), {"selected": [], "excluded": [], "blocked": []})

    def test_missing_or_incomplete_page_flags_block(self):
        for field in ("labels_complete", "prs_complete", "checkpoint_complete", "baseline_confirmed"):
            for flag in (False, None, 1):
                value = snapshot(); value[field] = flag
                result = daily.select(value)
                self.assertTrue(result["blocked"]); self.assertFalse(result["selected"])

    def test_api_error_and_nonarray_pages_block(self):
        for pages in (None, [], [{"message": "API rate limit exceeded"}], ["not a page"]):
            for field in ("label_pages", "pr_pages"):
                value = snapshot(); value[field] = pages
                self.assertTrue(daily.select(value)["blocked"])

    def test_unknown_pr_label_blocks_catalog_race(self):
        value = snapshot(); value["pr_pages"] = [[pr(labels=["high priority", "new label"])]]
        self.assertTrue(daily.select(value)["blocked"])

    def test_unknown_label_values_block(self):
        for labels in (None, "high priority", [None], [{"message": "403"}], [""]):
            value = snapshot(); value["pr_pages"][0][0]["labels"] = labels
            self.assertTrue(daily.select(value)["blocked"])

    def test_all_pages_and_daily_cap(self):
        value = snapshot(); value["pr_pages"] = [[pr(i) for i in range(1, 7)], [pr(i) for i in range(7, 13)]]
        result = daily.select(value)
        self.assertEqual([x["number"] for x in result["selected"]], list(range(1, 11)))
        self.assertEqual(len(result["excluded"]), 2)

    def test_repeated_pages_deduplicate(self):
        value = snapshot(); value["pr_pages"].append([pr()])
        self.assertEqual(len(daily.select(value)["selected"]), 1)

    def test_conflicting_paginated_head_blocks_entire_snapshot(self):
        value = snapshot(); value["pr_pages"].append([pr(head="b" * 40)])
        result = daily.select(value)
        self.assertFalse(result["selected"]); self.assertTrue(result["blocked"])

    def test_numeric_commit_evidence_cannot_hide_behind_duplicate_boolean(self):
        for invalid in (1, 0, 1.0, 0.0):
            for reverse in (False, True):
                value = snapshot(); bad = pr(); bad["new_commits_verified"] = invalid
                good = pr(); good["new_commits_verified"] = bool(invalid)
                value["pr_pages"] = [[bad], [good]]
                if reverse:
                    value["pr_pages"].reverse()
                result = daily.select(value)
                self.assertFalse(result["selected"]); self.assertTrue(result["blocked"])

    def test_stale_head_state_or_labels_blocks(self):
        for key, changed in (("head", "b" * 40), ("state", "closed"), ("labels", ["ready"])):
            value = snapshot(); value["pr_pages"][0][0]["current"][key] = changed
            result = daily.select(value)
            self.assertFalse(result["selected"]); self.assertTrue(result["blocked"])

    def test_label_order_is_not_staleness(self):
        value = snapshot(); value["pr_pages"][0][0]["current"]["labels"].reverse()
        self.assertEqual(len(daily.select(value)["selected"]), 1)

    def test_closed_pr_is_excluded(self):
        value = snapshot(); value["pr_pages"][0][0]["state"] = "closed"
        value["pr_pages"][0][0]["current"]["state"] = "closed"
        self.assertFalse(daily.select(value)["selected"])

    def test_comment_activity_and_policy_change_do_not_prove_new_commits(self):
        value = snapshot(); value["pr_pages"][0][0]["new_commits_verified"] = False
        value["delivered"] = [delivered(head="b" * 40, policy="previous")]
        self.assertFalse(daily.select(value)["selected"])

    def test_unknown_force_push_delta_blocks(self):
        for delta in (None, 1, "true"):
            value = snapshot(); value["pr_pages"][0][0]["new_commits_verified"] = delta
            self.assertTrue(daily.select(value)["blocked"])

    def test_same_head_is_covered_across_policies(self):
        for policy in (daily.POLICY, "previous"):
            value = snapshot(); value["delivered"] = [delivered(policy=policy)]
            self.assertFalse(daily.select(value)["selected"])

    def test_new_head_of_previously_reviewed_pr_is_eligible(self):
        value = snapshot(); value["delivered"] = [delivered(head="b" * 40)]
        self.assertEqual(len(daily.select(value)["selected"]), 1)

    def test_daily_cap_counts_distinct_prs_across_policy_versions(self):
        value = snapshot()
        value["delivered"] = [delivered(n, policy="previous", day=value["day"]) for n in range(1, 11)]
        value["delivered"].append(delivered(1, head="b" * 40, day=value["day"]))
        self.assertFalse(daily.select(value)["selected"])
        value["delivered"][0]["repository"] = "other/repo"
        self.assertFalse(daily.select(value)["selected"])
        value["delivered"].pop()
        self.assertEqual(len(daily.select(value)["selected"]), 1)

    def test_repository_case_does_not_reset_covered_head_or_daily_cap(self):
        # GitHub owner/repository identities are case-insensitive. Collector
        # spelling changes must not discard successful delivery coverage.
        value = snapshot()
        value["delivered"] = [delivered(repo="VLLM-PROJECT/ROUTER")]
        with self.subTest(boundary="covered head"):
            self.assertFalse(daily.select(value)["selected"])
        value["delivered"] = [delivered(n, day=value["day"], repo="Vllm-Project/Router")
                              for n in range(1, 11)]
        with self.subTest(boundary="daily cap"):
            self.assertFalse(daily.select(value)["selected"])
            self.assertFalse(daily.select(value)["blocked"])

    def test_malformed_repository_history_is_unknown(self):
        for repo in ("vllm-project", " vllm-project/router", "a/b/c", "a/", "a/../b",
                     "../router", "./router", "vllm-project/..", "vllm-project/."):
            value = snapshot(); value["delivered"] = [delivered(repo=repo)]
            result = daily.select(value)
            self.assertTrue(result["blocked"])
            self.assertFalse(result["selected"])

    def test_new_revision_of_already_counted_pr_does_not_consume_extra_slot(self):
        value = snapshot(); value["pr_pages"] = [[pr(1, head="b" * 40)]]
        value["delivered"] = [delivered(n, day=value["day"]) for n in range(1, 11)]
        self.assertEqual(len(daily.select(value)["selected"]), 1)

    def test_prior_day_does_not_consume_today_cap(self):
        value = snapshot(); value["delivered"] = [delivered(n) for n in range(1, 11)]
        self.assertEqual(len(daily.select(value)["selected"]), 1)

    def test_missing_or_malformed_history_blocks(self):
        for history in (None, {}, [{"message": "403"}], [delivered(number=True)], [delivered(day="not a day")]):
            value = snapshot(); value["delivered"] = history
            self.assertTrue(daily.select(value)["blocked"])

    def test_invalid_identity_and_head_block(self):
        for key, invalid in (("number", True), ("number", 0), ("head", None), ("head", ""), ("head", "abc")):
            value = snapshot(); value["pr_pages"][0][0][key] = invalid
            self.assertTrue(daily.select(value)["blocked"])

    def test_wrong_repository_and_bad_day_block(self):
        for key, invalid in (("repository", "other/repo"), ("day", "2026-02-30"), ("day", "20261005")):
            value = snapshot(); value[key] = invalid
            self.assertTrue(daily.select(value)["blocked"])

    def test_nonmapping_snapshot_is_unknown(self):
        for value in (None, [], {"message": "API error"}):
            self.assertTrue(daily.select(value)["blocked"])

    def test_snapshot_and_delivery_history_are_not_mutated(self):
        value = snapshot(); before = copy.deepcopy(value); daily.select(value)
        self.assertEqual(value, before)

    def test_cli_distinguishes_unknown_from_known_empty(self):
        command = ["python3", str(SKILL / "scripts/select_daily.py")]
        for data in ("not JSON", json.dumps({"message": "403"})):
            result = subprocess.run(command, input=data, text=True, capture_output=True)
            self.assertEqual(result.returncode, 2)
            self.assertTrue(json.loads(result.stdout)["blocked"])
        value = snapshot(); value["pr_pages"] = [[]]
        result = subprocess.run(command, input=json.dumps(value), text=True, capture_output=True)
        self.assertEqual(result.returncode, 0)
        self.assertFalse(json.loads(result.stdout)["selected"])


class PackagingTests(unittest.TestCase):
    def test_resources_install_without_source_policy_copy(self):
        with tempfile.TemporaryDirectory() as target:
            command = ["bash", str(ROOT / "scripts/sync-project.sh"), "--project", "router",
                       "--tools", "codex,claude,cursor", "--target", target]
            subprocess.run(command, check=True, capture_output=True)
            subprocess.run(command, check=True, capture_output=True)
            installed = Path(target) / "skills/repository-maintenance/references/projects/router"
            for relative in ("scripts/select_daily.py", "references/maintenance.md", "references/adjudicated-cases.json", "references/audit-2026-10-21.json", "references/audit-2026-10-28.json", "references/audit-2026-11-04.json", "references/audit-2026-11-11.json", "references/audit-2026-11-18.json", "references/audit-2026-11-25.json", "references/audit-2026-12-02.json"):
                self.assertEqual((installed / relative).read_bytes(), (SKILL / relative).read_bytes())
            result = subprocess.run(["python3", str(installed / "scripts/select_daily.py")],
                                    input=json.dumps(snapshot()), text=True, capture_output=True)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertEqual(len(json.loads(result.stdout)["selected"]), 1)
            (installed / "scripts/select_daily.py").write_text("human edit\n")
            result = subprocess.run(command, capture_output=True)
            self.assertNotEqual(result.returncode, 0)
            self.assertEqual((installed / "scripts/select_daily.py").read_text(), "human edit\n")

class EvidenceTests(unittest.TestCase):
    def setUp(self):
        self.data = json.loads((SKILL / "references/adjudicated-cases.json").read_text())
        self.cases = {case["id"]: case for case in self.data["cases"]}

    def test_freshness_audit_has_distinct_release_and_source_pins(self):
        data = json.loads((SKILL / "references/audit-2026-10-21.json").read_text())
        self.assertEqual(data["repository"], daily.REPOSITORY)
        for key in ("main", "previous_audit"):
            self.assertRegex(data[key], r"^[0-9a-f]{40}$")
        self.assertNotEqual(data["main"], data["previous_audit"])
        self.assertNotEqual(data["main"], data["release"]["commit"])
        self.assertEqual(data["commits_since_previous_audit"], 11)
        self.assertEqual(data["release"]["main_commits_after_release"], 21)
        paths = [source["path"] for source in data["sources"]]
        self.assertEqual(len(paths), len(set(paths)))
        for required in ("src/policies/kv_aware.rs", "src/kv_index/decode.rs",
                         "src/kv_index/admit.rs", "src/kv_index/subscriber.rs",
                         ".buildkite/pipeline.yml"):
            self.assertIn(required, paths)
        for source in data["sources"]:
            self.assertRegex(source["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(source["sha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(source["bytes"], 0)
            self.assertEqual(source["url"], "https://github.com/" + daily.REPOSITORY
                             + "/blob/" + data["main"] + "/" + source["path"])

    def test_current_audit_separates_draft_source_and_main(self):
        data = json.loads((SKILL / "references/audit-2026-10-28.json").read_text())
        self.assertEqual(data["repository"], daily.REPOSITORY)
        self.assertEqual(data["commits_since_previous_audit"], 19)
        self.assertEqual(data["changed_file_inventory_count"], 262)
        self.assertEqual(data["release"]["main_commits_after_release"], 40)
        self.assertNotEqual(data["main"], data["release"]["commit"])
        self.assertTrue(data["canonical"]["draft"])
        self.assertEqual(data["canonical"]["state"], "open")
        self.assertEqual(len(data["sources"]), 24)
        for source in data["sources"]:
            self.assertRegex(source["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(source["sha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(source["bytes"], 0)
            ref = (data["canonical"]["head"] if source["path"] == data["canonical"]["path"]
                   else data["main"])
            self.assertEqual(source["url"], "https://github.com/" + daily.REPOSITORY
                             + "/blob/" + ref + "/" + source["path"])

    def test_november_11_audit_keeps_release_and_partial_coverage_distinct(self):
        data = json.loads((SKILL / "references/audit-2026-11-11.json").read_text())
        self.assertEqual(data["repository"], daily.REPOSITORY)
        self.assertEqual(data["release"]["tag"], "v0.1.17")
        self.assertEqual(data["previous_audit"], data["release"]["commit"])
        self.assertEqual(data["main"], "485e7e24559c111353df9aefabdbbc03f24cd947")
        self.assertEqual(data["same_day_previous_tip"], "44312e5b52598c28033157f065d7ad352009084c")
        self.assertNotEqual(data["main"], data["release"]["commit"])
        self.assertEqual(data["commits_since_previous_audit"], 16)
        self.assertEqual(data["commits_since_same_day_pin"], 1)
        self.assertEqual(len(data["changed_paths"]), 56)
        self.assertEqual(data["release"]["main_commits_after_release"], 16)
        self.assertIn("Partial source audit", data["coverage"])
        self.assertFalse(data["selection_policy_changed"])
        self.assertFalse(data["live_review_checkpoint_advanced"])
        self.assertTrue(data["canonical"]["draft"])
        self.assertEqual(len(data["sources"]), 15)
        paths = [source["path"] for source in data["sources"]]
        self.assertEqual(len(paths), len(set(paths)))
        for required in (".buildkite/test-nightly.yml",
                         "tests/python/e2e/perf/router_policy/test_router_policy_scenarios.py",
                         "tests/python/e2e/perf/router_policy/cases/kv_aware.json"):
            self.assertIn(required, paths)
        for source in data["sources"]:
            expected = data["canonical"]["head"] if source["path"] == data["canonical"]["path"] else data["main"]
            self.assertEqual(source["commit"], expected)
            self.assertRegex(source["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(source["sha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(source["bytes"], 0)
            self.assertEqual(source["url"], f'https://github.com/{daily.REPOSITORY}/blob/{expected}/{source["path"]}')

    def test_november_18_audit_pins_main_delta_without_claiming_runtime_coverage(self):
        prior = json.loads((SKILL / "references/audit-2026-11-11.json").read_text())
        data = json.loads((SKILL / "references/audit-2026-11-18.json").read_text())
        self.assertEqual(data["repository"], daily.REPOSITORY)
        self.assertEqual(data["previous_audit"], prior["main"])
        self.assertEqual(data["release"]["commit"], prior["release"]["commit"])
        self.assertEqual(data["release"]["main_commits_after_release"], 23)
        self.assertNotIn(data["main"], (data["previous_audit"], data["release"]["commit"]))
        self.assertEqual(len(data["commits"]), data["commits_since_previous_audit"])
        self.assertEqual(data["commits"][0]["sha"], data["main"])
        self.assertEqual(len(set(data["changed_paths"])), 126)
        self.assertTrue(data["canonical"]["draft"])
        self.assertFalse(data["canonical"]["on_main"])
        self.assertFalse(data["selection_policy_changed"])
        self.assertFalse(data["live_review_checkpoint_advanced"])
        self.assertIn("Partial source audit", data["coverage"])
        sources = {source["path"]: source for source in data["sources"]}
        self.assertEqual(len(sources), len(data["sources"]))
        for path in ("src/routers/http/pd_types.rs", "tests/rust/grpc_pd_routing.rs",
                     ".buildkite/scripts/rust_coverage.sh",
                     "tests/python/helpers/completion_validation.py"):
            self.assertIn(path, sources)
        for path, source in sources.items():
            ref = data["canonical"]["head"] if path == data["canonical"]["path"] else data["main"]
            self.assertEqual(source["commit"], ref)
            self.assertEqual(source["url"], f"https://github.com/{daily.REPOSITORY}/blob/{ref}/{path}")
            self.assertRegex(source["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(source["sha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(source["bytes"], 0)

    def test_november_25_audit_separates_merged_source_and_draft(self):
        prior = json.loads((SKILL / "references/audit-2026-11-18.json").read_text())
        data = json.loads((SKILL / "references/audit-2026-11-25.json").read_text())
        self.assertEqual(data["previous_audit"], prior["main"])
        self.assertEqual(data["same_day_previous_tip"], "159dcfcfcd717765d48b2ad24267f2a073d2501b")
        self.assertEqual(data["main"], "8d4963c1699d0c53af5bdb665d47b6dbe6a8c166")
        self.assertEqual(data["commits_since_same_day_pin"], 1)
        self.assertEqual(data["release"]["commit"], prior["release"]["commit"])
        self.assertEqual(data["release"]["main_commits_after_release"], 37)
        self.assertEqual(len({item["sha"] for item in data["commits"]}), 14)
        self.assertEqual(len(data["commits"]), data["commits_since_previous_audit"])
        self.assertEqual(data["commits"][0]["sha"], data["main"])
        self.assertEqual(len(set(data["changed_paths"])), 204)
        self.assertIn("Partial source audit", data["coverage"])
        self.assertIn("Same-day tip refresh", data["coverage"])
        canonical = data["canonical"]
        self.assertTrue(canonical["draft"])
        self.assertFalse(canonical["on_main"])
        self.assertFalse(data["selection_policy_changed"])
        self.assertFalse(data["live_review_checkpoint_advanced"])
        self.assertEqual(data["sample_size"]["new_adjudicated_outcomes"], 0)
        self.assertEqual(data["sample_size"]["current_main_and_draft_sources_total"], 15)
        paths = [source["path"] for source in data["sources"]]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertIn("tests/python/integration/test_pd_merge_routing.py", paths)
        self.assertIn("tests/rust/grpc_policy_routing.rs", paths)
        for source in data["sources"]:
            path = source["path"]
            ref = canonical["head"] if path == canonical["path"] else data["main"]
            self.assertEqual(source["commit"], ref)
            self.assertEqual(source["url"], f"https://github.com/{daily.REPOSITORY}/blob/{ref}/{path}")

    def test_december_02_audit_pins_release_and_main_only_sources(self):
        prior = json.loads((SKILL / "references/audit-2026-11-25.json").read_text())
        data = json.loads((SKILL / "references/audit-2026-12-02.json").read_text())
        self.assertEqual(data["repository"], daily.REPOSITORY)
        self.assertEqual(data["previous_audit"], prior["main"])
        self.assertEqual(data["main"], "3b8c415c064c6f72b185a25c8dd731b4ae133354")
        self.assertEqual(data["release"]["tag"], "v0.1.18")
        self.assertEqual(data["release"]["commit"], "c3a2c64cbd5eeeef31c79f681757d6f2262b1d8e")
        self.assertEqual(data["release"]["main_commits_after_release"], 2)
        self.assertNotEqual(data["main"], data["release"]["commit"])
        self.assertEqual(data["commits_since_previous_audit"], 26)
        self.assertEqual(len(data["commits"]), data["commits_since_previous_audit"])
        self.assertEqual(data["commits"][0]["sha"], data["main"])
        self.assertEqual(len(set(data["changed_paths"])), 133)
        self.assertIn("Partial source audit", data["coverage"])
        self.assertIn("v0.1.18", data["coverage"])
        self.assertIn("main is 2 commits ahead", data["coverage"])
        canonical = data["canonical"]
        self.assertTrue(canonical["draft"])
        self.assertFalse(canonical["on_main"])
        self.assertEqual(canonical["head"], prior["canonical"]["head"])
        self.assertFalse(data["selection_policy_changed"])
        self.assertFalse(data["live_review_checkpoint_advanced"])
        self.assertEqual(data["sample_size"]["new_adjudicated_outcomes"], 0)
        self.assertEqual(data["sample_size"]["current_main_sources_rehashed_unchanged"], 7)
        self.assertEqual(data["sample_size"]["current_main_sources_rehashed_changed"], 7)
        self.assertEqual(data["sample_size"]["new_sources_pinned"], 5)
        self.assertEqual(data["sample_size"]["main_only_new_sources"], 1)
        self.assertEqual(data["sample_size"]["current_main_and_draft_sources_total"], 20)
        paths = [source["path"] for source in data["sources"]]
        self.assertEqual(len(paths), 20)
        self.assertEqual(len(paths), len(set(paths)))
        for required in (".agents/skills/program-ttl-tuning/SKILL.md",
                         "src/backend/frontend.rs",
                         "tests/rust/grpc_completion_frontend.rs",
                         "tests/python/e2e/perf/router_policy/test_router_policy_scenarios.py",
                         "tests/worker_health_auth.rs"):
            self.assertIn(required, paths)
        self.assertEqual(data["overlap_check"]["pr_6"], "68d7b38df04c382e9e51c9fde28428181d3bc5a8")
        self.assertEqual(data["overlap_check"]["pr_17"], "f01a5df38f337e65d80f420e6b22e0b30a5237af")
        self.assertFalse(data["overlap_check"]["router_path_overlap"])
        for source in data["sources"]:
            path = source["path"]
            ref = canonical["head"] if path == canonical["path"] else data["main"]
            self.assertEqual(source["commit"], ref)
            self.assertRegex(source["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(source["sha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(source["bytes"], 0)
            self.assertEqual(source["url"], f"https://github.com/{daily.REPOSITORY}/blob/{ref}/{path}")

    def test_december_09_routes_to_maintained_canonical_review(self):
        manifest = json.loads((SKILL / "references/audit-2026-12-09.json").read_text())
        prior = json.loads((SKILL / "references/audit-2026-12-02.json").read_text())
        loader = ROOT / "skills/repository-review-source/sources.json"
        alias = json.loads(loader.read_text())["router"]
        canonical = manifest["canonical"]
        self.assertEqual(alias, {"repository": daily.REPOSITORY, "path": canonical["path"]})
        self.assertTrue(canonical["on_main"])
        self.assertEqual(canonical["pr"], 584)
        self.assertEqual(manifest["previous_audit"], prior["main"])
        self.assertEqual(manifest["release"]["commit"], prior["release"]["commit"])
        self.assertEqual(len(manifest["commits"]), manifest["commits_since_previous_audit"])
        self.assertEqual(manifest["commits"][0]["sha"], manifest["main"])
        pins = manifest["sources"]
        self.assertEqual(len(pins), len({pin["path"] for pin in pins}))
        self.assertIn(canonical["path"], {pin["path"] for pin in pins})
        for pin in pins:
            self.assertEqual(pin["commit"], manifest["main"])
            self.assertRegex(pin["sha256"], r"^[0-9a-f]{64}$")
            self.assertEqual(pin["url"], f'https://github.com/{daily.REPOSITORY}/blob/{pin["commit"]}/{pin["path"]}')

    def test_december_09_later_pin_records_prefix_preparation_budget(self):
        later = json.loads((SKILL / "references/audit-2026-12-09-later.json").read_text())
        earlier = json.loads((SKILL / "references/audit-2026-12-09.json").read_text())
        self.assertEqual(later["repository"], daily.REPOSITORY)
        self.assertEqual(later["previous_audit"], earlier["main"])
        self.assertEqual(later["main"], "1e693ab45534a248d85d2a388a983fb6099c420f")
        self.assertEqual(later["commits_since_previous_audit"], 1)
        self.assertEqual(len(later["commits"]), 1)
        self.assertEqual(later["commits"][0]["sha"], later["main"])
        self.assertIn("#564", later["commits"][0]["subject"])
        self.assertEqual(len(set(later["changed_paths"])), 19)
        self.assertEqual(later["release"]["tag"], "v0.1.18")
        self.assertEqual(later["release"]["commit"], earlier["release"]["commit"])
        self.assertEqual(later["release"]["main_commits_after_release"], 23)
        self.assertEqual(later["canonical"], earlier["canonical"])
        self.assertFalse(later["selection_policy_changed"])
        self.assertFalse(later["live_review_checkpoint_advanced"])
        self.assertEqual(later["sample_size"]["new_adjudicated_outcomes"], 0)
        self.assertEqual(later["overlap_check"]["router_path_overlap"], False)
        pins = later["sources"]
        paths = [pin["path"] for pin in pins]
        self.assertEqual(len(paths), len(set(paths)))
        for required in (
            "src/backend/preprocess.rs",
            "docs/load_balancing/kv_aware.md",
            "docs/cli_reference.md",
            ".agents/skills/review-pr/SKILL.md",
        ):
            self.assertIn(required, paths)
        earlier_paths = {pin["path"] for pin in earlier["sources"]}
        self.assertTrue(earlier_paths.issubset(set(paths)))
        for pin in pins:
            self.assertEqual(pin["commit"], later["main"])
            self.assertRegex(pin["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(pin["sha256"], r"^[0-9a-f]{64}$")
            self.assertGreater(pin["bytes"], 0)
            self.assertEqual(pin["url"], f'https://github.com/{daily.REPOSITORY}/blob/{pin["commit"]}/{pin["path"]}')
        maintenance = (SKILL / "references/maintenance.md").read_text()
        self.assertIn("## Historical bounded refresh, 2026-12-09 Asia/Shanghai (later pin)", maintenance)
        self.assertIn("## Historical bounded refresh, 2026-12-09 Asia/Shanghai (earlier pin)", maintenance)
        self.assertIn("audit-2026-12-09-later.json", maintenance)
        self.assertIn("#564", maintenance)

    def test_december_16_audit_pins_router_release_and_changed_contracts(self):
        refs = SKILL / "references"
        data = json.loads((refs / "audit-2026-12-16.json").read_text())
        previous = json.loads((refs / "audit-2026-12-09-later.json").read_text())
        self.assertEqual(data["repository"], daily.REPOSITORY)
        self.assertEqual(data["previous_audit"], previous["main"])
        self.assertEqual(data["release"]["commit"], data["main"])
        self.assertEqual(data["release"]["tag"], "v0.1.18.1")
        self.assertEqual(data["commits_since_previous_audit"], len(data["commits"]))
        self.assertEqual(len(data["changed_paths"]), len(set(data["changed_paths"])))
        self.assertIs(data["selection_policy_changed"], False)
        paths = {pin["path"] for pin in data["sources"]}
        self.assertTrue({
            ".agents/skills/review-pr/SKILL.md",
            "py_src/vllm_router/worker_kv_layout/http_endpoint.py",
            "src/routers/http/vllm_pd_router.rs",
            ".buildkite/release-pipeline.yml",
        }.issubset(paths))
        for pin in data["sources"]:
            self.assertEqual(pin["commit"], data["main"])
            self.assertRegex(pin["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(pin["sha256"], r"^[0-9a-f]{64}$")
        self.assertIn("(audit-2026-12-16.json)", (refs / "maintenance.md").read_text())

    def test_november_audit_pins_new_pd_completion_and_ci_sources(self):
        data = json.loads((SKILL / "references/audit-2026-11-04.json").read_text())
        previous = json.loads((SKILL / "references/audit-2026-10-28.json").read_text())
        overnight = "7b6ff6903c779f8cca51427b34bc68e943936d67"
        tip = "3451e66a8ba5416d3e3e8eb3d9ee604211cde042"
        self.assertEqual(data["repository"], daily.REPOSITORY)
        self.assertEqual(data["main"], tip)
        self.assertEqual(data["previous_audit"], overnight)
        self.assertEqual(data["commits_since_previous_audit"], 1)
        self.assertEqual(data["changed_file_inventory_count"], 4)
        self.assertEqual(data["release"]["commit"], previous["release"]["commit"])
        self.assertEqual(data["release"]["tag"], "v0.1.16")
        self.assertEqual(data["release"]["main_commits_after_release"], 64)
        self.assertEqual(data["release"]["lightweight_tag"], "v0.1.17")
        self.assertEqual(data["release"]["lightweight_tag_commit"], tip)
        self.assertIs(data["release"]["github_release_for_v0.1.17"], False)
        self.assertNotEqual(data["main"], data["release"]["commit"])
        self.assertEqual(data["canonical"], previous["canonical"])
        paths = [source["path"] for source in data["sources"]]
        self.assertEqual(len(paths), 39)
        self.assertEqual(len(paths), len(set(paths)))
        for required in (data["canonical"]["path"],
                         "src/routers/http/pd_router.rs", "src/routers/http/pd_kv_state.rs",
                         "src/routers/http/pd_program_adapter.rs", "src/routers/http/pd_warm_remote.rs",
                         "src/routers/http/completion_route.rs", "src/backend/completion.rs",
                         "src/backend/grpc.rs", "tests/rust/grpc_pd_routing.rs",
                         "tests/rust/completion_preparation.rs", "Cargo.toml", "pytest.ini",
                         ".buildkite/pipeline.yml", ".buildkite/scripts/upload_pipeline.py",
                         ".buildkite/test-ready.yml", ".buildkite/test-merge.yml",
                         ".buildkite/test-nightly.yml"):
            self.assertIn(required, paths)
        cargo = next(source for source in data["sources"] if source["path"] == "Cargo.toml")
        self.assertEqual(cargo["git_blob_sha"], "257e5c1eb7e159c18d29195dc5d777e2eb3c197d")
        self.assertEqual(cargo["sha256"], "b0c88d64ca7cd6c8ca79fabffa0f743c442fc57bf3118599573c211431659c4f")
        self.assertEqual(cargo["bytes"], 8685)
        for source in data["sources"]:
            self.assertRegex(source["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(source["sha256"], r"^[0-9a-f]{64}$")
            self.assertIs(type(source["bytes"]), int)
            self.assertGreater(source["bytes"], 0)
            ref = (data["canonical"]["head"] if source["path"] == data["canonical"]["path"]
                   else data["main"])
            self.assertEqual(source["url"], "https://github.com/" + daily.REPOSITORY
                             + "/blob/" + ref + "/" + source["path"])

    def test_source_hashes_lines_and_adjudication_are_bounded(self):
        import hashlib
        self.assertEqual(self.data["repository"], daily.REPOSITORY)
        self.assertEqual(self.data["sample_size"]["defect_families"], 2)
        self.assertEqual(len(self.cases), 4)
        self.assertIn("not runtime execution", self.data["adjudication"]["method"])
        for case in self.cases.values():
            self.assertRegex(case["commit"], r"^[0-9a-f]{40}$")
            for field in ("trigger", "consequence", "independent_reasoning", "severity_reason", "test_reasoning"):
                self.assertTrue(case[field].strip())
        records = [(case["commit"], case["source"]) for case in self.cases.values()]
        records += [(s["commit"], s) for group in self.data["supporting_sources"].values() for s in group]
        for commit, source in records:
            self.assertRegex(source["git_blob_sha"], r"^[0-9a-f]{40}$")
            self.assertRegex(source["sha256"], r"^[0-9a-f]{64}$")
            self.assertEqual(source["line_url"], f'https://github.com/{daily.REPOSITORY}/blob/{commit}/{source["path"]}#L{source["line_start"]}-L{source["line_end"]}')
            self.assertEqual(len(source["excerpt"].splitlines()), source["line_end"] - source["line_start"] + 1)
            self.assertEqual(hashlib.sha256(source["excerpt"].encode()).hexdigest(), source["excerpt_sha256"])

    def test_severity_routing_and_production_reachability_limits(self):
        for case in self.cases.values():
            self.assertIn(case["pair"], ("PR271", "PR272"))
            if case["outcome"] == "specific-defect-absent":
                self.assertIsNone(case["severity"])
            else:
                self.assertEqual(case["outcome"], "defect-present")
                self.assertEqual(case["severity"], "P2")
            if case["pair"] == "PR271":
                self.assertEqual(case["mechanism"], "header-values")
                self.assertIn("HTTP", case["route"]["primary"])
            else:
                self.assertEqual(case["mechanism"], "utf8-suffix")
                self.assertIn("library", case["route"]["primary"])
        self.assertIn("No production router caller", self.cases["pr272-before"]["consequence"])
        self.assertIn("not whole-PR approval", self.cases["pr271-fixed"]["severity_reason"])

    def test_header_model_preserves_duplicates_and_existing_filter(self):
        # Supplementary model of the pinned operations, not execution of Rust.
        import re
        def model(case_id, pairs):
            text = self.cases[case_id]["source"]["excerpt"]
            operations = re.findall(r'headers\.(insert|append)\(name\.clone\(\), value\.clone\(\)\)', text)
            self.assertEqual(len(operations), 1)
            blocked = set(re.findall(r'"([a-z-]+)"', text.split('!matches!(', 1)[1]))
            result = {}
            for key, value in pairs:
                if key.lower() in blocked:
                    continue
                if operations[0] == "insert":
                    result[key] = [value]
                else:
                    result.setdefault(key, []).append(value)
            return result
        pairs = [("set-cookie", "a=1"), ("set-cookie", "b=2"),
                 ("content-type", "application/json"), ("connection", "close"),
                 ("transfer-encoding", "chunked")]
        self.assertEqual(model("pr271-before", pairs), {"set-cookie": ["b=2"], "content-type": ["application/json"]})
        self.assertEqual(model("pr271-fixed", pairs), {"set-cookie": ["a=1", "b=2"], "content-type": ["application/json"]})
        self.assertEqual(model("pr271-before", [("content-type", "text/plain")]), model("pr271-fixed", [("content-type", "text/plain")]))

    def test_utf8_model_exposes_old_panic_and_safe_byte_accounting(self):
        old = self.cases["pr272-before"]["source"]["excerpt"]
        new = self.cases["pr272-fixed"]["source"]["excerpt"]
        self.assertIn('check_text.len() - i', old)
        self.assertIn('char_indices().rev()', new)
        self.assertIn('partial_match_len.max(suffix.len())', new)
        def partial(text, stop, fixed):
            # Only the partial-scan mechanism: complete-stop handling is upstream.
            raw, stop_raw = text.encode(), stop.encode()
            starts = ([len(text[:i].encode()) for i in range(len(text) - 1, -1, -1)] if fixed
                      else [len(raw) - i for i in range(1, min(len(raw), len(stop_raw) - 1) + 1)])
            length = 0
            for start in starts:
                suffix = raw[start:]
                suffix.decode()  # Models Rust's UTF-8 boundary requirement.
                if fixed and len(suffix) >= len(stop_raw):
                    break
                if stop_raw.startswith(suffix):
                    length = max(length, len(suffix))
            return length
        for text, stop, expected in [("é", "éx", 2), ("结", "结束", 3),
                                     ("🙂", "🙂x", 4), ("é🙂", "STOP", 0)]:
            with self.assertRaises(UnicodeDecodeError):
                partial(text, stop, False)
            self.assertEqual(partial(text, stop, True), expected)
        self.assertEqual(partial("ST", "STOP", False), 2)
        self.assertEqual(partial("ST", "STOP", True), 2)
        self.assertEqual(partial("é🙂!", "é🙂x", True), 0)
        self.assertEqual(partial("éa", "abc", True), 1)
        self.assertEqual(partial("abx", "abc", True), 0)

    def test_upstream_regression_sources_cover_bounded_clean_cases(self):
        header_tests = self.data["supporting_sources"]["PR271"][0]["excerpt"]
        stop_tests = self.data["supporting_sources"]["PR272"][0]["excerpt"]
        self.assertIn('test_preserve_repeated_set_cookie_headers', header_tests)
        self.assertIn('test_preserve_response_headers_filters_hop_by_hop_headers', header_tests)
        for name in ('test_partial_hidden_stop_completion', 'test_partial_visible_stop_completion',
                     'test_partial_stop_released_after_mismatch', 'test_unicode_text_without_partial_stop'):
            self.assertIn(name, stop_tests)
        self.assertIn('for visible in [false, true]', stop_tests)


if __name__ == "__main__":
    unittest.main()
