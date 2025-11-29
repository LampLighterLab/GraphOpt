from pathlib import Path

from graphopt.io_utils import load_problem, load_solution
from graphopt.validation import validate_solution
from graphopt.visualization import render_pygal

# --- Configuration (edit these when trying new instances/paths) ---
INSTANCE_NAME = "un_1_3"  # matches filenames in data/ and solutions/
OUTPUT_DIR = Path("visualizations")
SKIP_VISUALIZATION = False
# ------------------------------------------------------------------


def main() -> None:
    repo_root = Path(__file__).resolve().parent

    problem_path = repo_root / "data" / INSTANCE_NAME
    solution_path = repo_root / "solutions" / INSTANCE_NAME

    problem = load_problem(problem_path)
    solution = load_solution(solution_path)
    validation = validate_solution(problem, solution, instance_name=INSTANCE_NAME, emit_report=True)

    if SKIP_VISUALIZATION:
        return

    output_dir = OUTPUT_DIR if OUTPUT_DIR.is_absolute() else repo_root / OUTPUT_DIR
    output_path = output_dir / f"{INSTANCE_NAME}.svg"

    svg_path = render_pygal(problem, solution, output_path, instance_name=INSTANCE_NAME, validation=validation)
    print(f"Visualization written to {svg_path}")


if __name__ == "__main__":
    main()
