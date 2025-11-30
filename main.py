from pathlib import Path

from graphopt.io_utils import (
    load_instance,
    solution_path,
    visualization_path,
    write_solution,
)
from graphopt.validation import compute_total_cost, validate_solution
from graphopt.visualization import render_pygal

# --- Configuration ---
PROBLEM_NAME = "un_1_3"  # matches filenames in data/
SOLUTION_VARIANT = "generated"  # will be written to solutions/<problem>/<variant>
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
    problem, _ = load_instance(repo_root, PROBLEM_NAME)

    solution = trivial_solver(problem)

    sol_path = solution_path(repo_root, PROBLEM_NAME, SOLUTION_VARIANT)
    write_solution(sol_path, solution)
    print(f"Wrote solution to {sol_path}")

    instance_label = f"{PROBLEM_NAME}/{SOLUTION_VARIANT}"
    validation = validate_solution(problem, solution, instance_name=instance_label, emit_report=True)

    vis_label = f"{PROBLEM_NAME.replace('/', '_')}__{SOLUTION_VARIANT}"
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

    output_path = visualization_path(repo_root, PROBLEM_NAME, SOLUTION_VARIANT, OUTPUT_DIR)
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
