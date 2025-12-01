import numpy as np

from graphopt.validation import compute_total_cost, validate_solution


def make_problem(sources, sinks):
    return {
        "sources": np.array(sources, dtype=float),
        "sinks": np.array(sinks, dtype=float),
    }


def test_cost_computation():
    problem = make_problem(
        sources=[(0, 0)],
        sinks=[
            (0, 4),
            (1, 0),
            (-1, 0),
        ],
    )
    edges = [(0, 1), (0, 2), (0, 3)]

    assert compute_total_cost(problem, edges) == 6
    solution = {"cost": 6, "is_optimal": False, "edges": edges}
    result = validate_solution(problem, solution)
    assert result["valid"]
    assert result["claimed_cost_matches"]


def test_simple_one_sink_solution_valid():
    problem = {"sources": np.array([[0.0, 0.0]]), "sinks": np.array([[3.0, 0.0]])}
    edges = [(0, 1)]
    cost = compute_total_cost(problem, edges)
    solution = {"cost": cost, "is_optimal": False, "edges": edges}

    result = validate_solution(problem, solution)
    assert result["valid"]
    assert result["claimed_cost_matches"]
