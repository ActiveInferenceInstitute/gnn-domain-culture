"""Reproducible exploratory pilot for Study 24 (cumulative culture)."""

from __future__ import annotations

import argparse
import hashlib
import json
import statistics
import tempfile
from pathlib import Path
from typing import Any

from .core import (
    COMPONENTS,
    COPY_MUTATION_PROBABILITY,
    DEMO_BUDGET,
    ENV_A,
    ENV_B,
    GENERATIONS,
    INITIAL_ON_PROBABILITY,
    LEARNERS,
    POLICIES,
    SEARCH_EXPLORATION_PROBABILITY,
    SEEDS,
    SEED_BASE,
    SHIFT_GENERATION,
    is_finite_row,
    known_discovery_loss_trace,
    run_all_populations,
)

ROOT = Path(__file__).resolve().parents[1]
EVIDENCE_DIR = ROOT / "evidence"


def json_bytes(value: Any) -> bytes:
    return (json.dumps(value, indent=2, sort_keys=True, allow_nan=False) + "\n").encode("utf-8")


def write_json(path: Path, value: Any) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(json_bytes(value))


def sha256_file(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def collect_protocol() -> dict[str, Any]:
    return {
        "schema": "culture-pilot-protocol/v1",
        "study": "GNN Research Study 24: Cumulative culture and technology",
        "date": "2026-12-22",
        "release_boundary": "Local exploratory synthetic artifact-lineage pilot only. No remote writes, publication, merge or deposit. No empirical cultural-evolution or human-transmission claim; artifact genealogies are synthetic.",
        "pinned_design": {
            "learners": LEARNERS,
            "generations": GENERATIONS,
            "components": COMPONENTS,
            "demo_budget": DEMO_BUDGET,
            "seeds": SEEDS,
            "seed_base": SEED_BASE,
            "initial_on_probability": INITIAL_ON_PROBABILITY,
            "copy_mutation_probability": COPY_MUTATION_PROBABILITY,
            "search_exploration_probability": SEARCH_EXPLORATION_PROBABILITY,
            "environment_a_weights": list(ENV_A),
            "environment_b_weights": list(ENV_B),
            "shift_generation": SHIFT_GENERATION,
            "environment_rule": "ENV_A for generations 1..8; ENV_B for generations 9..16; optimal A artifact 111000 payoff 12, optimal B artifact 000111 payoff 12, old A optimum becomes -6 under B",
            "transmission": "each learner receives exactly two demos per generation under every policy; copying policies choose one demo and mutate one random bit with probability 0.15; individual search ignores demos and accepts one random bit flip from its own artifact if payoff non-decreasing (or with probability 0.10)",
            "prestige": "initial random [0, 0.5); copied child inherits parent prestige + 1; individual search keeps own prestige",
            "artifact_definition": "6-bit component design, payoff = weighted sum of enabled components in the current environment",
        },
        "comparison": {
            "policies": list(POLICIES),
            "retained_improvement": "end of ENV_A mean payoff minus initial mean payoff",
            "independent_rediscoveries": "learner steps where child turns on a component absent from its source and strictly improves payoff under current environment",
            "post_shift_performance": "first ENV_B generation mean payoff, mean payoff over last 4 generations, best artifact ENV_B payoff, and recovery (last 4 mean minus first B)",
            "known_trace": "scripted initial -> discovery -> retained transmission -> high-prestige loss trace replayed under ENV_A",
        },
        "gate_checks": "known discovery and loss replay, equal demonstration budgets across policies, all policies present, finite metrics, deterministic replay.",
        "limitations": [
            "Synthetic 6-bit artifact and weighted-sum payoff; no versioned artifact component graph or real transmission records were downloaded.",
            "Synthetic prestige is copy-count lineage prestige; no demonstrator reliability inference or payoff observation noise.",
            "Only two environments with one abrupt shift and 10 seeds; no overlapping generations, teaching or communication network.",
            "Copying and individual search operate under one simplified learner update rule; empirical cultural claims remain out of scope.",
        ],
    }


def summarize(rows: list[dict[str, Any]], known: dict[str, Any]) -> dict[str, Any]:
    policies: dict[str, Any] = {}
    for policy in POLICIES:
        selected = [row for row in rows if row["policy"] == policy]
        policies[policy] = {
            "n_seeds": len(selected),
            "initial_mean_payoff": round(statistics.fmean(r["initial_mean_payoff"] for r in selected), 9),
            "end_env_a_mean_payoff": round(statistics.fmean(r["end_env_a_mean_payoff"] for r in selected), 9),
            "retained_improvement_a": round(statistics.fmean(r["retained_improvement_a"] for r in selected), 9),
            "first_env_b_mean_payoff": round(statistics.fmean(r["first_env_b_mean_payoff"] for r in selected), 9),
            "final_env_b_mean_payoff": round(statistics.fmean(r["final_env_b_mean_payoff"] for r in selected), 9),
            "post_shift_recovery": round(statistics.fmean(r["post_shift_recovery"] for r in selected), 9),
            "best_artifact_env_b": round(statistics.fmean(r["best_artifact_env_b"] for r in selected), 9),
            "independent_rediscoveries": round(
                statistics.fmean(r["independent_rediscoveries"] for r in selected), 9
            ),
        }
    pairwise = {}
    lookup = {policy: [row for row in rows if row["policy"] == policy] for policy in POLICIES}
    for left, right in (
        ("payoff_biased_copying", "individual_search"),
        ("payoff_biased_copying", "prestige_bias"),
        ("individual_search", "prestige_bias"),
    ):
        entry = {}
        for metric in (
            "retained_improvement_a",
            "final_env_b_mean_payoff",
            "post_shift_recovery",
            "independent_rediscoveries",
        ):
            diffs = [
                a[metric] - b[metric]
                for a, b in zip(lookup[left], lookup[right])
            ]
            entry[metric] = round(statistics.fmean(diffs), 9)
        pairwise[f"{left}_minus_{right}"] = entry
    expected_demo_events = LEARNERS * GENERATIONS * DEMO_BUDGET
    equal_demos = all(
        row["demonstrations_per_learner"] == DEMO_BUDGET
        and row["demonstration_events"] == expected_demo_events
        for row in rows
    )
    all_finite = all(is_finite_row(row) for row in rows)
    rediscoveries_tracked = all(row["independent_rediscoveries"] >= 0 for row in rows) and any(
        row["independent_rediscoveries"] > 0 for row in rows
    )
    known_ok = known["checks"]["known_discovery_and_loss_replayed"]
    gate = {
        "rows": len(rows),
        "policies_present": sorted(policies) == sorted(POLICIES),
        "equal_demonstration_budgets": equal_demos,
        "demonstrations_per_learner": DEMO_BUDGET,
        "total_demonstration_events_per_run": expected_demo_events,
        "all_metrics_finite": all_finite,
        "independent_rediscoveries_tracked": rediscoveries_tracked,
        "known_discovery_and_loss_replayed": known_ok,
        "environment_shift_generation": SHIFT_GENERATION,
        "environments_differ": ENV_A != ENV_B,
    }
    gate["pilot_gate_satisfied"] = bool(
        gate["policies_present"]
        and equal_demos
        and all_finite
        and rediscoveries_tracked
        and known_ok
        and ENV_A != ENV_B
    )
    return {
        "schema": "culture-pilot-analysis/v1",
        "unit_of_analysis": "synthetic 24-learner x 16-generation artifact population (3 policies x 10 seeds = 30 runs)",
        "policies": policies,
        "pairwise_mean_differences": pairwise,
        "known_discovery_loss_trace": known,
        "gate_checks": gate,
    }


def write_report(path: Path, analysis: dict[str, Any]) -> None:
    gate = analysis["gate_checks"]
    lines = [
        "# Cumulative culture and technology pilot",
        "",
        "Local exploratory synthetic artifact-lineage pilot for GNN Research Study 24. No remote write or public release occurred.",
        "",
        "## Gate checks",
        "",
        f"- Rows **{gate['rows']}**; all policies present: **{gate['policies_present']}**; equal demonstration budgets: **{gate['equal_demonstration_budgets']}** ({gate['demonstrations_per_learner']} demos/learner/generation, {gate['total_demonstration_events_per_run']} events/run).",
        f"- All metrics finite: **{gate['all_metrics_finite']}**; independent rediscoveries tracked: **{gate['independent_rediscoveries_tracked']}**; known discovery/loss trace replayed: **{gate['known_discovery_and_loss_replayed']}**.",
        f"- Environments differ: **{gate['environments_differ']}**; shift at generation **{gate['environment_shift_generation']}**.",
        "",
        "## Policy comparison (mean over 10 seeds)",
        "",
        "| Policy | Initial | End ENV_A | Retained A improvement | First ENV_B | Final ENV_B (last 4) | Post-shift recovery | Best artifact ENV_B | Rediscoveries |",
        "|---|---:|---:|---:|---:|---:|---:|---:|---:|",
    ]
    for policy in POLICIES:
        p = analysis["policies"][policy]
        lines.append(
            f"| {policy} | {p['initial_mean_payoff']:.2f} | {p['end_env_a_mean_payoff']:.2f} | "
            f"{p['retained_improvement_a']:.2f} | {p['first_env_b_mean_payoff']:.2f} | "
            f"{p['final_env_b_mean_payoff']:.2f} | {p['post_shift_recovery']:.2f} | "
            f"{p['best_artifact_env_b']:.2f} | {p['independent_rediscoveries']:.1f} |"
        )
    known = analysis["known_discovery_loss_trace"]
    lines.extend(
        [
            "",
            "## Known discovery and loss trace (ENV_A)",
            "",
            "| Stage | Action | Artifact | Prestige | Payoff |",
            "|---|---|---|---:|---:|",
        ]
    )
    for event in known["events"]:
        bits = "".join(str(bit) for bit in event["artifact"])
        lines.append(
            f"| {event['stage']} | {event['action']} | {bits} | {event['prestige']:.1f} | {event['payoff_env_a']:.1f} |"
        )
    lines.extend(
        [
            "",
            "## Interpretation boundary",
            "",
            "Synthetic 6-bit artifact population with weighted-sum payoff, synthetic copy-count prestige and one abrupt environment shift. Payoff-biased copying retains more improvement in the stable environment, while individual search records many more independent rediscoveries and stronger post-shift recovery; neither prestige-biased copying nor copying in general is supported as an empirical human-transmission law. No remote or public claim follows.",
            "",
        ]
    )
    path.write_text("\n".join(lines), encoding="utf-8")


def generate_all(out_dir: Path) -> None:
    out_dir.mkdir(parents=True, exist_ok=False)
    rows = run_all_populations()
    known = known_discovery_loss_trace()
    analysis = summarize(rows, known)
    write_json(out_dir / "protocol.json", collect_protocol())
    write_json(out_dir / "population-results.json", rows)
    write_json(out_dir / "known-trace.json", known)
    write_json(out_dir / "analysis.json", analysis)
    write_report(out_dir / "report.md", analysis)
    manifest_files = {}
    for path in sorted(out_dir.rglob("*")):
        if path.is_file() and path.name != "manifest.json":
            manifest_files[path.relative_to(out_dir).as_posix()] = {
                "sha256": sha256_file(path),
                "bytes": path.stat().st_size,
            }
    code_files = {}
    for folder in ("culture_study", "tests", "tools"):
        for path in sorted((ROOT / folder).glob("*.py")):
            code_files[path.relative_to(ROOT).as_posix()] = sha256_file(path)
    code_files["run.sh"] = sha256_file(ROOT / "run.sh")
    write_json(
        out_dir / "manifest.json",
        {
            "schema": "culture-manifest/v1",
            "created_by": "culture_study.study",
            "evidence_files": manifest_files,
            "code_files": code_files,
        },
    )


def verify_existing() -> dict[str, Any]:
    existing = EVIDENCE_DIR
    if not existing.is_dir():
        raise ValueError("Evidence directory missing")
    manifest = json.loads((existing / "manifest.json").read_text(encoding="utf-8"))
    for relative, expected in manifest["evidence_files"].items():
        if sha256_file(existing / relative) != expected["sha256"]:
            raise ValueError(f"Evidence changed: {relative}")
    for relative, expected in manifest["code_files"].items():
        if sha256_file(ROOT / relative) != expected:
            raise ValueError(f"Code changed: {relative}")
    with tempfile.TemporaryDirectory(prefix="culture-replay-") as folder:
        replay = Path(folder) / "evidence"
        generate_all(replay)
        for relative in ("protocol.json", "population-results.json", "known-trace.json", "analysis.json", "report.md"):
            if (existing / relative).read_bytes() != (replay / relative).read_bytes():
                raise ValueError(f"Replay mismatch: {relative}")
    return {
        "ok": True,
        "evidence_files_checked": len(manifest["evidence_files"]),
        "replayed_files": 5,
        "manifest_sha256": sha256_file(existing / "manifest.json"),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    run_parser = sub.add_parser("run")
    run_parser.add_argument("--out", type=Path, default=EVIDENCE_DIR)
    sub.add_parser("verify")
    args = parser.parse_args()
    if args.command == "run":
        target = args.out.resolve()
        if target.exists():
            raise SystemExit(f"Refusing to overwrite {target}")
        generate_all(target)
        print(f"Wrote evidence to {target}")
    else:
        print(json.dumps(verify_existing(), indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
