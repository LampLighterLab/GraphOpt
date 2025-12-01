from pathlib import Path

import solvers
from graphopt.io_utils import load_problem
from graphopt.validation import validate_solution


def load_sample_problem():
    repo_root = Path(__file__).resolve().parents[1]
    return load_problem(repo_root / "data" / "un_1_3")


def test_all_solvers_produce_valid_solution():
    problem = load_sample_problem()
    for name in solvers.solver_names():
        solver_fn = solvers.get_solver(name)
        solution = solver_fn(problem)
        result = validate_solution(problem, solution)
        assert result["valid"], f"{name} produced an invalid solution: {result}"
