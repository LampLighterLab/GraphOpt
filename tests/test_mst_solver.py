import numpy as np

from graphopt.validation import compute_total_cost, validate_solution
from solvers.dp import minimum_spanning_forest_source_rooted


def make_problem(sources, sinks):
    return {"sources": np.array(sources, dtype=float), "sinks": np.array(sinks, dtype=float)}


def test_mst_on_three_nodes():
    # Triangle with (0,0), (1,0), (0,1); MST cost should be 2
    problem = make_problem(sources=[(0, 0)], sinks=[(1, 0), (0, 1)])
    solution = minimum_spanning_forest_source_rooted(problem)
    result = validate_solution(problem, solution)
    assert result["valid"]
    assert abs(solution["cost"] - 2.0) < 1e-6


def test_mst_matches_manual_star():
    # One center at (0,0), three sinks at unit distance; MST is star with cost 3
    problem = make_problem(
        sources=[(0, 0)],
        sinks=[(1, 0), (0, 1), (-1, 0)],
    )
    solution = minimum_spanning_forest_source_rooted(problem)
    result = validate_solution(problem, solution)
    assert result["valid"]
    assert abs(solution["cost"] - 3.0) < 1e-6
