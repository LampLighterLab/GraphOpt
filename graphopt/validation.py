from __future__ import annotations

import math
from collections import deque
from typing import Iterable, List, Tuple

import numpy as np

from .models import Edge, Problem, Solution, ValidationResult


def compute_total_cost(problem: Problem, edges: Iterable[Edge]) -> float:
    """Compute the total Euclidean cost of all edges."""
    coords = problem.node_coordinates
    total = 0.0
    for u, v in edges:
        total += float(np.linalg.norm(coords[u - 1] - coords[v - 1]))
    return total


def validate_solution(problem: Problem, solution: Solution) -> ValidationResult:
    """Validate connectivity of a solution and compare claimed vs. computed cost."""
    total_nodes = problem.total_nodes
    invalid_edges: List[Edge] = []
    adjacency: List[List[int]] = [[] for _ in range(total_nodes)]

    for u, v in solution.edges:
        if not (1 <= u <= total_nodes and 1 <= v <= total_nodes):
            invalid_edges.append((u, v))
            continue
        # store zero-based for traversal
        adjacency[u - 1].append(v - 1)
        adjacency[v - 1].append(u - 1)

    visited = [False] * total_nodes
    queue: deque[int] = deque()

    for src_idx in range(problem.num_sources):
        visited[src_idx] = True
        queue.append(src_idx)

    while queue:
        current = queue.popleft()
        for neighbor in adjacency[current]:
            if not visited[neighbor]:
                visited[neighbor] = True
                queue.append(neighbor)

    unreachable_sinks: List[int] = []
    for sink_offset in range(problem.num_sinks):
        node_idx = problem.num_sources + sink_offset
        if not visited[node_idx]:
            unreachable_sinks.append(node_idx + 1)  # convert back to 1-based id

    computed_cost = compute_total_cost(problem, [edge for edge in solution.edges if edge not in invalid_edges])
    claimed_cost_matches = math.isclose(computed_cost, solution.cost, rel_tol=1e-6, abs_tol=1e-9)
    valid = not invalid_edges and not unreachable_sinks

    return ValidationResult(
        valid=valid,
        unreachable_sinks=unreachable_sinks,
        invalid_edges=invalid_edges,
        computed_cost=computed_cost,
        claimed_cost_matches=claimed_cost_matches,
    )
