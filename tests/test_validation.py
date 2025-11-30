import numpy as np

from graphopt.validation import compute_total_cost, validate_solution


def make_problem(sources, sinks):
    return {"sources": np.array(sources, dtype=float), "sinks": np.array(sinks, dtype=float)}


def test_compute_total_cost_simple():
    problem = make_problem(sources=[(0, 0)], sinks=[(1, 0)])
    edges = [(1, 2)]
    cost = compute_total_cost(problem, edges)
    assert cost == 1.0


def test_incorrect_solution_cost_flagged():
    problem = make_problem(sources=[(0, 0)], sinks=[(1, 0)])
    solution = {"cost": 2.0, "is_optimal": False, "edges": [(1, 2)]}

    result = validate_solution(problem, solution)
    assert result["valid"] is True
    assert result["claimed_cost_matches"] is False


def test_unreachable_sink_detected():
    problem = make_problem(sources=[(0, 0)], sinks=[(1, 0), (2, 0)])
    # Only connect first sink
    solution = {"cost": 2.0, "is_optimal": False, "edges": [(1, 2)]}

    result = validate_solution(problem, solution)
    assert result["valid"] is False
    assert result["unreachable_sinks"] == [3]


def test_duplicate_edges_flagged():
    problem = make_problem(sources=[(0, 0)], sinks=[(1, 0)])
    # Duplicate edge (undirected)
    solution = {"cost": 2.0, "is_optimal": False, "edges": [(1, 2), (2, 1)]}

    result = validate_solution(problem, solution)
    assert result["valid"] is False
    assert result["duplicate_edges"] == [(2, 1)]
