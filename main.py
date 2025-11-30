from pathlib import Path

from graphopt.io_utils import load_problem, write_solution
from graphopt.validation import compute_total_cost, validate_solution
from graphopt.visualization import render_pygal

# --- Configuration ---
INSTANCE_NAME = "un_1_3"  # matches filenames in data/
SOLUTION_VARIANT = "generated"  # will be written to solutions/<instance>/<variant>
OUTPUT_DIR = Path("visualizations")
SHOW_IN_BROWSER = True
# ----------------------


def trivial_solver(problem):
    """Example solver: connect every sink to the first source."""
    num_sources = len(problem["sources"])
    num_sinks = len(problem["sinks"])
    if num_sources == 0:
        raise ValueError("Problem has no sources to connect sinks.")
    edges = []
    for sink_idx in range(num_sinks):
        sink_node_id = num_sources + sink_idx + 1  # 1-based ids, sources first
        edges.append((1, sink_node_id))

    cost = compute_total_cost(problem, edges)
    return {"cost": cost, "is_optimal": False, "edges": edges}


def main():
    repo_root = Path(__file__).resolve().parent
    problem_path = repo_root / "data" / INSTANCE_NAME
    problem = load_problem(problem_path)

    solution = trivial_solver(problem)

    solution_dir = repo_root / "solutions" / INSTANCE_NAME
    solution_path = solution_dir / SOLUTION_VARIANT
    write_solution(solution_path, solution)
    print(f"Wrote solution to {solution_path}")

    validation = validate_solution(
        problem,
        solution,
        instance_name=f"{INSTANCE_NAME}/{SOLUTION_VARIANT}",
        emit_report=True,
    )

    vis_label = f"{INSTANCE_NAME.replace('/', '_')}__{SOLUTION_VARIANT}"
    if SHOW_IN_BROWSER:
        render_pygal(
            problem,
            solution,
            output_path=None,
            instance_name=vis_label,
            validation=validation,
            display_only=True,
        )
        print("Visualization opened in browser (temporary file).")
        return

    output_dir = OUTPUT_DIR if OUTPUT_DIR.is_absolute() else repo_root / OUTPUT_DIR
    output_path = output_dir / f"{vis_label}.svg"
    svg_path = render_pygal(
        problem,
        solution,
        output_path,
        instance_name=vis_label,
        validation=validation,
        display_only=False,
    )
    print(f"Visualization written to {svg_path}")


if __name__ == "__main__":
    main()
