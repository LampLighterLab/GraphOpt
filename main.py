from __future__ import annotations

import argparse
from pathlib import Path

from graphopt.io_utils import load_problem, load_solution
from graphopt.validation import validate_solution
from graphopt.visualization import render_pygal


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Validate and visualize utilidor network solutions.")
    parser.add_argument("instance", help="Instance name (expects data/<name> and solutions/<name>)")
    parser.add_argument(
        "--output-dir",
        default="visualizations",
        help="Directory to write visualization SVGs (default: visualizations/)",
    )
    parser.add_argument(
        "--skip-visualization",
        action="store_true",
        help="Skip rendering the visualization (useful for quick validation)",
    )
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    repo_root = Path(__file__).resolve().parent

    problem_path = repo_root / "data" / args.instance
    solution_path = repo_root / "solutions" / args.instance

    problem = load_problem(problem_path)
    solution = load_solution(solution_path)
    validation = validate_solution(problem, solution)

    status = "VALID" if validation.valid else "INVALID"
    print(f"[{status}] {args.instance}")
    print(f"- claimed cost: {solution.cost:.3f} (optimal flag: {int(solution.is_optimal)})")
    print(f"- recomputed cost: {validation.computed_cost:.3f}")
    if not validation.claimed_cost_matches:
        print("  note: claimed and computed costs differ")
    if validation.invalid_edges:
        print(f"- invalid edges (node ids out of range): {validation.invalid_edges}")
    if validation.unreachable_sinks:
        print(f"- unreachable sink node ids: {validation.unreachable_sinks}")

    if args.skip_visualization:
        return

    output_dir = Path(args.output_dir)
    if not output_dir.is_absolute():
        output_dir = repo_root / output_dir
    output_path = output_dir / f"{args.instance}.svg"

    svg_path = render_pygal(problem, solution, output_path, instance_name=args.instance, validation=validation)
    print(f"Visualization written to {svg_path}")


if __name__ == "__main__":
    main()
