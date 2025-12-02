import numpy as np

from graphopt.generator import generate_problem


def test_generate_problem_shapes_and_ranges():
    problem = generate_problem(2, 3, x_range=(0, 1), y_range=(10, 11), seed=42)
    assert problem["sources"].shape == (2, 2)
    assert problem["sinks"].shape == (3, 2)
    assert np.all(problem["sources"][:, 0] >= 0) and np.all(problem["sources"][:, 0] <= 1)
    assert np.all(problem["sources"][:, 1] >= 10) and np.all(problem["sources"][:, 1] <= 11)
    assert np.all(problem["sinks"][:, 0] >= 0) and np.all(problem["sinks"][:, 0] <= 1)
    assert np.all(problem["sinks"][:, 1] >= 10) and np.all(problem["sinks"][:, 1] <= 11)
 