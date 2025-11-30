from pathlib import Path

from graphopt.io_utils import load_instance, visualization_path
from graphopt.validation import validate_solution
from graphopt.visualization import render_pygal

# --- Configuration (edit these when trying new instances/paths) ---
PROBLEM_NAME = "un_1_3"  # matches filenames in data/
SOLUTION_VARIANT = "incomplete"  # file under solutions/<problem>/
OUTPUT_DIR = Path("visualizations")
SKIP_VISUALIZATION = False
SHOW_IN_BROWSER = False  # if True, open in browser instead of saving to disk
# ------------------------------------------------------------------


def main() -> None:
    repo_root = Path(__file__).resolve().parent

    problem, solution = load_instance(repo_root, PROBLEM_NAME, SOLUTION_VARIANT)
    instance_label = f"{PROBLEM_NAME}/{SOLUTION_VARIANT}"
    validation = validate_solution(problem, solution, instance_name=instance_label, emit_report=True)

    if SKIP_VISUALIZATION:
        return

    if SHOW_IN_BROWSER:
        render_pygal(
            problem,
            solution,
            output_path=None,
            instance_name=instance_label,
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
        instance_name=instance_label,
        validation=validation,
        display_only=False,
    )
    print(f"Visualization written to {svg_path}")


if __name__ == "__main__":
    main()
