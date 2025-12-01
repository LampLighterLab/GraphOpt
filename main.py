from pathlib import Path

from graphopt.io_utils import (
    load_instance,
    solution_path,
    visualization_path,
    write_solution,
)
from graphopt.visualization import render_pygal
import solvers

# --- Configuration ---
PROBLEM_NAME = "un_1_3"  # matches filenames in data/
SOLUTION_VARIANT = "generated"  # will be written to solutions/<problem>/<variant>
OUTPUT_DIR = Path("visualizations")
DISPLAY_VISUAL = True  # open in browser
SAVE_VISUAL = True  # write SVG to disk
SOLVER_NAME = "greedy_nearest_source"  # choose solver key from available solvers
# ----------------------


def main():
    repo_root = Path(__file__).resolve().parent
    problem, _ = load_instance(repo_root, PROBLEM_NAME)

    solver_fn = solvers.get_solver(SOLVER_NAME)
    solution = solver_fn(problem)

    sol_path = solution_path(repo_root, PROBLEM_NAME, SOLUTION_VARIANT)
    write_solution(sol_path, solution)
    print(f"Wrote solution to {sol_path}")

    vis_label = f"{PROBLEM_NAME.replace('/', '_')}__{SOLUTION_VARIANT}"
    output_path = visualization_path(
        repo_root, PROBLEM_NAME, SOLUTION_VARIANT, OUTPUT_DIR
    )
    svg_path = render_pygal(
        problem,
        solution,
        output_path=output_path,
        instance_name=vis_label,
        validation=None,
        display=DISPLAY_VISUAL,
        save=SAVE_VISUAL,
    )
    if DISPLAY_VISUAL:
        print("Visualization opened in browser (temporary file).")
    if svg_path:
        print(f"Visualization written to {svg_path}")


if __name__ == "__main__":
    main()
