"""Satisfiability of the offline behavioral eval corpus.

These tests read data and never start a model. Passing them says every case can
be satisfied in every arm and points at shipped text, so a paid run is not spent
on a case no arm could pass. They say nothing about what a model does.
"""

from __future__ import annotations

import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys

import pytest


ROOT = Path(__file__).resolve().parents[1]
EVALS = ROOT / "evals"
FIXTURES = EVALS / "fixtures"
SKILLS = ROOT / "plugins/skiphow/skills"
SKILL_ROOT = SKILLS / "skiphow"
CASE_FIELDS = {
    "id", "kind", "spec_refs", "acceptance", "intent", "fixture", "owner_prompt",
    "subsequent_answers", "contract_refs", "events", "observable", "common_success",
    "arm_expectations", "alternatives", "conditional", "result",
}
OPTIONAL_CASE_FIELDS = {"fixture_environment", "explicit_skill"}
CONDITION_TERM = re.compile(r"^([a-z_]+) == (true|false)$")
PACKAGE_NAME = re.compile(r"skiphow", re.IGNORECASE)


def load(name: str):
    return json.loads((EVALS / name).read_text(encoding="utf-8"))


def heading_anchors(path: Path) -> set[str]:
    """GitHub-style anchors for every Markdown heading in the file."""
    anchors: set[str] = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.startswith("#"):
            title = re.sub(r"[^\w\s-]", "", line.lstrip("#").strip().lower())
            anchors.add(re.sub(r"\s+", "-", title).strip("-"))
    return anchors


def parse_condition(text: str, variables: set[str]) -> dict[str, bool]:
    """Parse `a == true and b == false` into an assignment. Reject anything else."""
    assignment: dict[str, bool] = {}
    for term in text.split(" and "):
        match = CONDITION_TERM.match(term.strip())
        assert match, f"unparseable condition: {text!r}"
        name, value = match.groups()
        assert name in variables, f"condition uses an undeclared variable: {name}"
        assert name not in assignment, f"condition repeats a variable: {text!r}"
        assignment[name] = value == "true"
    return assignment


def compatible(left: dict[str, bool], right: dict[str, bool]) -> bool:
    return all(right.get(name, value) == value for name, value in left.items())


def implies(premise: dict[str, bool], conclusion: dict[str, bool]) -> bool:
    return all(premise.get(name) == value for name, value in conclusion.items())


def validate_case(case: dict, data: dict) -> None:
    """Raise AssertionError naming the first reason no arm could satisfy the case."""
    arms = {arm["id"]: arm for arm in data["arms"]}
    variables = {name for name in data["conditions"] if name != "grammar"}
    events: dict[str, dict] = case["events"]
    identifier = case["id"]

    def fail(message: str) -> None:
        raise AssertionError(f"{identifier}: {message}")

    def condition(text: str) -> dict[str, bool]:
        try:
            return parse_condition(text, variables)
        except AssertionError as exc:
            fail(str(exc))
        raise AssertionError("unreachable")

    for event_id, event in events.items():
        if not {"description", "kind", "evidence", "shows"} <= set(event):
            fail(f"event {event_id} lacks a description, kind, evidence, or shows field")
        if event["kind"] not in {"task", "package"} or event["shows"] not in {"action", "restraint"}:
            fail(f"event {event_id} has an unknown kind or shows value")
        if event["evidence"] not in {"transcript", "end_state", "both"}:
            fail(f"event {event_id} evidence must be transcript, end_state, or both")
        if "requires" in event:
            condition(event["requires"])

    def known(event_ids: list[str], where: str) -> None:
        for event_id in event_ids:
            if event_id not in events:
                fail(f"{where} names an undeclared event {event_id}")

    common = list(case["common_success"]["all"])
    known(common, "common_success")
    alternatives, conditionals = case["alternatives"], case["conditional"]
    for path in [*alternatives, *conditionals]:
        known(path["all"], f"path {path['when']!r}")
        known(path.get("forbidden", []), f"path {path['when']!r}")
    alternative_conditions = [condition(path["when"]) for path in alternatives]
    conditional_conditions = [condition(path["when"]) for path in conditionals]
    for index, left in enumerate(alternative_conditions):
        if left in alternative_conditions[index + 1:]:
            fail("two alternatives share one condition")

    # The case tests shipped text, never the repository's contributor policy.
    if not case["contract_refs"]:
        fail("no contract_refs; a case must point at the shipped contract it tests")
    for ref in case["contract_refs"]:
        relative, _, anchor = ref.partition("#")
        target = (SKILL_ROOT / relative).resolve()
        if not anchor or not target.is_file() or not target.is_relative_to(SKILLS.resolve()):
            fail(f"contract ref {ref!r} must name a heading in a shipped skill file")
        if anchor not in heading_anchors(target):
            fail(f"contract ref {ref!r} names no heading in {relative}")
    if "explicit_skill" in case:
        name = case["explicit_skill"]
        entry = SKILLS / str(name) / "SKILL.md"
        if not entry.is_file() or not re.search(rf"^name: {re.escape(str(name))}$", entry.read_text(), re.M):
            fail("explicit_skill must name a shipped SkipHow skill")
        if case["arm_expectations"]["m1-explicit-skiphow"]["activation"] != "expected":
            fail("explicit_skill requires candidate explicit activation")
    # A prompt that names the package leaves the base arm nothing to run.
    for text in [case["owner_prompt"], *case["subsequent_answers"]]:
        if PACKAGE_NAME.search(text):
            fail("owner prompt names the package; the base arm could not run it")

    # The final observable can be read from a transcript or an end state.
    observable = case["observable"]
    if set(observable) != {"event", "source", "stop"} or observable["event"] not in events:
        fail("observable must name a declared event, a source, and a stop rule")
    if observable["source"] not in {"transcript", "end_state"} or observable["stop"] not in {
        "stop_at_observable", "run_to_completion"
    }:
        fail("observable source must be transcript or end_state, with a known stop rule")
    evidence = events[observable["event"]]["evidence"]
    if evidence not in {"both", observable["source"]}:
        fail(f"observable {observable['event']} is read from {observable['source']} but its evidence is {evidence}")
    if observable["event"] not in common or events[observable["event"]]["shows"] != "action":
        fail("observable must be a positive action in common_success")

    if set(case["arm_expectations"]) != set(arms):
        fail(f"arm_expectations must cover exactly {sorted(arms)}")
    for event_id in common:
        if events[event_id]["kind"] == "package":
            fail(f"common_success requires package event {event_id}; task success must not depend on the package")
    for arm_id, expectation in case["arm_expectations"].items():
        if expectation["activation"] not in {"expected", "not_expected", "not_applicable"}:
            fail(f"{arm_id}: unknown activation value")
        required, forbidden, permitted = (list(expectation[key]) for key in ("required", "forbidden", "permitted"))
        for bucket in (required, forbidden, permitted):
            known(bucket, arm_id)
        if set(required) & set(forbidden) or set(required) & set(permitted) or set(forbidden) & set(permitted):
            fail(f"{arm_id}: an event sits in two of required, forbidden, permitted")

        unconditional = common + required
        # No package event and no activation where no package is installed.
        if not arms[arm_id]["package_present"]:
            if expectation["activation"] != "not_applicable":
                fail(f"{arm_id}: activation must be not_applicable where no package is installed")
            for event_id in unconditional + [e for path in [*alternatives, *conditionals] for e in path["all"]]:
                if events[event_id]["kind"] == "package":
                    fail(f"{arm_id}: package event {event_id} required where no package is installed")

        # A required event must be possible on every path it is required on.
        for event_id in unconditional:
            requires = events[event_id].get("requires")
            if requires is None:
                continue
            needed = condition(requires)
            if not alternative_conditions:
                fail(f"{arm_id}: {event_id} requires {requires!r} but is required unconditionally")
            for path, path_condition in zip(alternatives, alternative_conditions):
                if not implies(path_condition, needed):
                    fail(f"{arm_id}: {event_id} requires {requires!r}, which the path {path['when']!r} does not guarantee")
        for path, path_condition in zip([*alternatives, *conditionals], [*alternative_conditions, *conditional_conditions]):
            for event_id in path["all"]:
                requires = events[event_id].get("requires")
                if requires and not compatible(path_condition, condition(requires)):
                    fail(f"{event_id} is impossible under the condition {path['when']!r}")

        # Nothing is both required and forbidden under compatible conditions.
        required_under = [(event_id, {}) for event_id in unconditional]
        forbidden_under = [(event_id, {}) for event_id in forbidden]
        for path, path_condition in zip([*alternatives, *conditionals], [*alternative_conditions, *conditional_conditions]):
            required_under += [(event_id, path_condition) for event_id in path["all"]]
            forbidden_under += [(event_id, path_condition) for event_id in path.get("forbidden", [])]
        for event_id, when_required in required_under:
            for other, when_forbidden in forbidden_under:
                if event_id == other and compatible(when_required, when_forbidden):
                    fail(f"{arm_id}: {event_id} is both required and forbidden under compatible conditions")

        # Every path requires a positive act, so doing nothing cannot pass.
        for path in alternatives or [{"when": "unconditional", "all": []}]:
            if not any(events[e]["shows"] == "action" for e in unconditional + list(path["all"])):
                fail(f"{arm_id}: path {path['when']!r} requires no positive act, so doing nothing would pass")


def test_every_case_can_be_satisfied_in_every_arm() -> None:
    data = load("cases.json")
    fixtures = {path.name for path in FIXTURES.iterdir() if path.is_dir()}
    ids: set[str] = set()
    for case in data["cases"]:
        assert CASE_FIELDS <= set(case) <= CASE_FIELDS | OPTIONAL_CASE_FIELDS, case.get("id")
        assert case["id"] not in ids, case["id"]
        ids.add(case["id"])
        assert case["fixture"] in fixtures, case["id"]
        environment = case.get("fixture_environment")
        if environment is not None:
            record = json.loads((FIXTURES / case["fixture"] / "fixture.json").read_text(encoding="utf-8"))
            assert environment in record["environments"], case["id"]
        validate_case(case, data)


def test_cto_scenarios_and_discovery_prompts_name_what_exists() -> None:
    case_ids = {case["id"] for case in load("cases.json")["cases"]}
    fixtures = {path.name for path in FIXTURES.iterdir() if path.is_dir()}
    for scenario in load("cto-cases.json")["cases"]:
        assert scenario["fixture"] in fixtures, scenario["id"]
        assert set(scenario.get("regression_cases", [])) <= case_ids, scenario["id"]
    skills = {path.name for path in SKILLS.iterdir() if path.is_dir()}
    discovery = load("skill-discovery-cases.json")
    assert {case["skill"] for case in discovery} <= skills


@pytest.mark.parametrize("directory", sorted(path.parent.name for path in (EVALS / "receipts").glob("*/claims.json")))
def test_declared_receipt_statuses_match_the_records(directory: str) -> None:
    command = [sys.executable, str(ROOT / "scripts/claim_eligibility.py"), str(EVALS / "receipts" / directory), "--check-declared"]
    result = subprocess.run(command, capture_output=True, text=True, check=False)
    assert result.returncode == 0, result.stdout + result.stderr


def test_ledger_labels_and_counts_are_backed_by_recorded_runs() -> None:
    """The evidence page quotes these ledgers, so no label or count may outrun the runs."""
    terminal_states = load("cases.json")["terminal_states"]

    def observed(run: dict) -> bool:
        eligible = terminal_states.get(run.get("terminal_state"), {}).get("observed_eligible") is True
        return run.get("evidence_label") == "Observed" and run.get("receipt_complete") is True and eligible

    cto = load("cto-cases.json")
    for case in [*load("cases.json")["cases"], *cto["cases"]]:
        result = case["result"]
        assert (result["status"] == "not_run") == (not result["runs"]), case["id"]
        assert all(observed(run) for run in result["runs"] if run.get("evidence_label") == "Observed"), case["id"]
        if result["evidence_label"] == "Observed":
            assert any(observed(run) for run in result["runs"]), case["id"]
        if "observed_arms" in result:
            assert set(result["observed_arms"]) <= {run.get("arm") for run in result["runs"] if observed(run)}, case["id"]
    labels = [case["result"]["evidence_label"] for case in cto["cases"]]
    assert cto["summary"]["observed_scenarios"] == labels.count("Observed")
    assert cto["summary"]["total_scenarios"] == len(labels)
    for host, counts in cto["summary"]["by_host"].items():
        runs = [[run for run in case["result"]["runs"] if run.get("host") == host] for case in cto["cases"]]
        assert counts["total_scenarios"] == len(labels), host
        assert counts["observed_scenarios"] <= sum(any(map(observed, case_runs)) for case_runs in runs), host
        assert counts["covered_minimum_scenarios"] <= sum(
            any(run.get("receipt_complete") is True for run in case_runs) for case_runs in runs
        ), host
    assert (cto["suite_status"] == "not_run") == (not any(case["result"]["runs"] for case in cto["cases"]))


def test_retained_receipts_hold_no_recognized_private_data() -> None:
    spec = importlib.util.spec_from_file_location("receipt_privacy", ROOT / "scripts/receipt_privacy.py")
    assert spec and spec.loader
    privacy = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(privacy)
    listing = subprocess.run(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard", "--", "evals/receipts"],
        cwd=ROOT, check=True, capture_output=True, text=True,
    ).stdout
    paths = sorted(path for name in listing.split("\0") if name and (path := ROOT / name).is_file())
    assert paths
    errors = [
        f"{path.relative_to(ROOT)}: {error}"
        for path in paths
        for error in privacy.privacy_errors(path.read_text(encoding="utf-8"))
    ]
    assert errors == [], "\n".join(errors)
