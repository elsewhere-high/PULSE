"""Generate an Arbiter Hacks V1 multi-policy evacuation arbitration scorecard."""

from __future__ import annotations

import argparse
from dataclasses import asdict
import html
import json
from pathlib import Path
from typing import Any, Dict, List

from .experiment import choose_best, run_all, run_search
from .model import Control, no_intervention, reference_control, simulate


def evaluate_policy_arbitration(
    demand: int = 1000,
    rounds: int = 20,
    seed: int = 2026,
    eval_seeds: tuple[int, ...] = (7, 17, 29),
) -> Dict[str, Any]:
    """Compare baseline, preset reference, and best search trial across seeds."""
    trials = run_search(demand=demand, rounds=rounds, seed=seed)
    winner = choose_best(trials)
    winner_ctrl_dict = winner["control"]
    winner_ctrl = Control(
        tuple(winner_ctrl_dict["signal_offsets"]),
        tuple(winner_ctrl_dict["route_weights"]),
        float(winner_ctrl_dict["departure_delay"]),
    )

    candidates: Dict[str, Control] = {
        "baseline_no_intervention": no_intervention(),
        "reference_control": reference_control(),
        f"search_winner_trial_{winner['trial']}": winner_ctrl,
    }

    rows: List[Dict[str, Any]] = []
    for name, ctrl in candidates.items():
        seed_runs = [simulate(demand, ctrl, seed=s)[0].to_dict() for s in eval_seeds]
        avg_completion = sum(r["completion_rate"] for r in seed_runs) / len(seed_runs)
        avg_max_queue = sum(r["max_queue"] for r in seed_runs) / len(seed_runs)
        avg_osc = sum(r["oscillation_index"] for r in seed_runs) / len(seed_runs)
        any_spillback = any(r["spillback"] for r in seed_runs)
        max_cons_err = max(abs(r["conservation_error"]) for r in seed_runs)
        rows.append(
            {
                "policy": name,
                "control": asdict(ctrl),
                "avg_completion_rate": round(avg_completion, 6),
                "avg_max_queue": round(avg_max_queue, 3),
                "avg_oscillation_index": round(avg_osc, 6),
                "any_spillback": any_spillback,
                "max_conservation_error": max_cons_err,
                "seed_runs": seed_runs,
            }
        )

    baseline_row = rows[0]
    best_row = max(
        rows,
        key=lambda r: (
            0 if r["any_spillback"] else 1,
            r["avg_completion_rate"],
            -r["avg_oscillation_index"],
            -r["avg_max_queue"],
        ),
    )

    return {
        "project": "PULSE",
        "competition": "Arbiter Hacks V1 (General Track)",
        "demand": demand,
        "rounds": rounds,
        "eval_seeds": list(eval_seeds),
        "recommended_policy": best_row["policy"],
        "queue_reduction_vs_baseline": round(
            baseline_row["avg_max_queue"] - best_row["avg_max_queue"], 3
        ),
        "oscillation_reduction_vs_baseline": round(
            baseline_row["avg_oscillation_index"] - best_row["avg_oscillation_index"], 6
        ),
        "policies": rows,
    }


def write_arbiter_bundle(output: Path) -> Dict[str, Any]:
    """Run mechanistic pipeline + arbitration scorecard and emit Markdown/HTML artifacts."""
    summary = run_all(output)
    scorecard = evaluate_policy_arbitration()
    (output / "arbiter_scorecard.json").write_text(
        json.dumps(scorecard, ensure_ascii=False, indent=2), encoding="utf-8"
    )

    md_lines = [
        "# PULSE — Evacuation Strategy Arbitration Report (Arbiter Hacks V1)",
        "",
        f"- **Demand**: `{scorecard['demand']}` vehicles | **Evaluation Seeds**: `{scorecard['eval_seeds']}`",
        f"- **Recommended Policy**: `{scorecard['recommended_policy']}`",
        f"- **Max Queue Reduction vs Baseline**: `{scorecard['queue_reduction_vs_baseline']}` vehicles",
        f"- **Oscillation Reduction vs Baseline**: `{scorecard['oscillation_reduction_vs_baseline']}`",
        "",
        "| Policy | Avg Completion | Avg Max Queue | Avg Oscillation | Spillback | Max Conservation Error |",
        "| --- | ---: | ---: | ---: | --- | ---: |",
    ]
    for row in scorecard["policies"]:
        md_lines.append(
            f"| `{row['policy']}` | {row['avg_completion_rate']:.4f} | {row['avg_max_queue']:.1f} | "
            f"{row['avg_oscillation_index']:.4f} | {row['any_spillback']} | {row['max_conservation_error']:.1e} |"
        )
    (output / "arbiter_report.md").write_text("\n".join(md_lines) + "\n", encoding="utf-8")

    queue_svg = (output / "queue_response.svg").read_text(encoding="utf-8")
    boundary_svg = (output / "demand_boundary.svg").read_text(encoding="utf-8")

    table_rows = "\n".join(
        f"<tr><td><code>{html.escape(r['policy'])}</code></td>"
        f"<td>{r['avg_completion_rate']:.4f}</td>"
        f"<td>{r['avg_max_queue']:.1f}</td>"
        f"<td>{r['avg_oscillation_index']:.4f}</td>"
        f"<td>{'NO' if not r['any_spillback'] else 'YES'}</td>"
        f"<td>{r['max_conservation_error']:.1e}</td></tr>"
        for r in scorecard["policies"]
    )
    html_doc = f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>PULSE — Evacuation Policy Arbitration Scorecard</title>
<style>
  body {{ font-family: system-ui, -apple-system, sans-serif; margin: 2rem auto; max-width: 1020px; padding: 0 1rem; background: #f8fafc; color: #0f172a; }}
  .card {{ background: #fff; border: 1px solid #e2e8f0; border-radius: 14px; padding: 1.25rem 1.5rem; margin-bottom: 1.25rem; box-shadow: 0 1px 2px rgba(0,0,0,.04); }}
  h1 {{ margin: 0 0 .4rem; font-size: 1.5rem; }}
  .meta {{ color: #475569; font-size: .92rem; margin: 0; }}
  table {{ width: 100%; border-collapse: collapse; margin-top: .75rem; font-size: .92rem; }}
  th, td {{ text-align: left; padding: .6rem .75rem; border-bottom: 1px solid #e2e8f0; }}
  th {{ color: #475569; font-weight: 600; }}
  .grid {{ display: grid; grid-template-columns: repeat(auto-fit, minmax(420px, 1fr)); gap: 1rem; }}
  svg {{ width: 100%; height: auto; }}
</style>
</head>
<body>
  <div class="card">
    <h1>PULSE — Evacuation Strategy Arbitration Scorecard</h1>
    <p class="meta">Arbiter Hacks V1 · Recommended: <strong>{html.escape(scorecard['recommended_policy'])}</strong> · Max Queue Drop: <strong>{scorecard['queue_reduction_vs_baseline']} vehicles</strong> · Stability Boundary: <strong>{html.escape(str(summary['candidate_boundary']))}</strong></p>
    <table>
      <thead><tr><th>Policy</th><th>Avg Completion</th><th>Avg Max Queue</th><th>Avg Oscillation</th><th>Spillback</th><th>Conservation Error</th></tr></thead>
      <tbody>{table_rows}</tbody>
    </table>
  </div>
  <div class="grid">
    <div class="card">{queue_svg}</div>
    <div class="card">{boundary_svg}</div>
  </div>
</body>
</html>
"""
    (output / "index.html").write_text(html_doc, encoding="utf-8")
    return scorecard


def main() -> None:
    parser = argparse.ArgumentParser(prog="pulse-arbiter", description=__doc__)
    parser.add_argument("--output", default="results/arbiter_demo", help="output directory")
    args = parser.parse_args()
    scorecard = write_arbiter_bundle(Path(args.output))
    print(json.dumps(scorecard, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
