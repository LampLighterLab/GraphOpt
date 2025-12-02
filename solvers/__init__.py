"""Solver entry points and registry."""

from .heuristic import connect_all_to_first_source, greedy_nearest_neighbor, greedy_nearest_source
from .dp import minimum_spanning_forest_source_rooted
from . import utils

SOLVERS = {
    "connect_all_to_first_source": connect_all_to_first_source,
    "greedy_nearest_source": greedy_nearest_source,
    "greedy_nearest_neighbor": greedy_nearest_neighbor,
    "minimum_spanning_forest_source_rooted": minimum_spanning_forest_source_rooted,
}


def solver_names():
    return list(SOLVERS.keys())


def get_solver(name):
    if name not in SOLVERS:
        raise ValueError(f"Unknown solver '{name}'. Options: {solver_names()}")
    return SOLVERS[name]


__all__ = [
    "connect_all_to_first_source",
    "greedy_nearest_source",
    "greedy_nearest_neighbor",
    "minimum_spanning_forest_source_rooted",
    "get_solver",
    "solver_names",
    "utils",
]
