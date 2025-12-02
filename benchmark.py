from pathlib import Path
import time

import solvers
from graphopt.io_utils import load_problem, make_output_paths, write_solution
from graphopt.validation import validate_solution
from graphopt.visualization import render_pygal

# --- Configuration ---
PROBLEMS = ["un_2_20"]
SOLVERS = [
    "greedy_nearest_source",
    "greedy_nearest_neighbor",
    "minimum_spanning_forest_source_rooted",
]
OUTPUT_DIR = Path("visualizations")
DISPLAY_VISUAL = False
SAVE_VISUAL = True
# ----------------------


def run_benchmark():
    repo_root = Path(__file__).resolve().parent
    results = []
    for problem_name in PROBLEMS:
        problem = load_problem(repo_root / "data" / problem_name)
        for solver_name in SOLVERS:
            solver_fn = solvers.get_solver(solver_name)
            t0 = time.perf_counter()
            solution = solver_fn(problem)
            dt = time.perf_counter() - t0
            validation = validate_solution(problem, solution)
            results.append(
                {
                    "problem": problem_name,
                    "solver": solver_name,
                    "time_sec": dt,
                    "cost": solution["cost"],
                    "valid": validation["valid"],
                }
            )
            print(
                f"{problem_name} | {solver_name:25s} | cost {solution['cost']:.3f} | "
                f"{'VALID' if validation['valid'] else 'INVALID'} | {dt:.4f}s"
            )

            # write solution to solutions/<problem>/<solver>
            sol_path, vis_path = make_output_paths(
                repo_root, problem_name, solver_name, OUTPUT_DIR
            )
            write_solution(sol_path, solution)

            if DISPLAY_VISUAL or SAVE_VISUAL:
                render_pygal(
                    problem,
                    solution,
                    output_path=vis_path,
                    instance_name=f"{problem_name}__{solver_name}",
                    validation=validation,
                    display=DISPLAY_VISUAL,
                    save=SAVE_VISUAL,
                )
    return results


if __name__ == "__main__":
    run_benchmark()
