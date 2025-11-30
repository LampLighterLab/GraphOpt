import math
from collections import deque

import numpy as np


def compute_total_cost(problem, edges):
    """Compute the total Euclidean cost of all edges."""
    coords = np.vstack([problem["sources"], problem["sinks"]])
    total = 0.0
    for u, v in edges:
        total += float(np.linalg.norm(coords[u - 1] - coords[v - 1]))
    return total


def _classify_edges(edges, total_nodes):
    """Split edges into valid, invalid (out of range), and duplicates."""
    invalid = []
    duplicates = []
    adjacency = [[] for _ in range(total_nodes)]
    seen = set()

    for u, v in edges:
        if not (1 <= u <= total_nodes and 1 <= v <= total_nodes):
            invalid.append((u, v))
            continue
        normalized = tuple(sorted((u, v)))
        if normalized in seen:
            duplicates.append((u, v))
            continue
        seen.add(normalized)
        adjacency[u - 1].append(v - 1)
        adjacency[v - 1].append(u - 1)

    return adjacency, invalid, duplicates


def _reachable_from_sources(num_sources, adjacency, total_nodes):
    """BFS from all sources to mark reachable nodes."""
    reached = [False] * total_nodes
    queue = deque()
    for src_idx in range(num_sources):
        reached[src_idx] = True
        queue.append(src_idx)

    while queue:
        current = queue.popleft()
        for neighbor in adjacency[current]:
            if not reached[neighbor]:
                reached[neighbor] = True
                queue.append(neighbor)
    return reached


def _find_unreachable_sinks(num_sources, num_sinks, reached):
    """Return 1-based sink node ids that are not connected to any source."""
    unreachable = []
    for sink_offset in range(num_sinks):
        node_idx = num_sources + sink_offset
        if not reached[node_idx]:
            unreachable.append(node_idx + 1)
    return unreachable


def _print_report(result, solution, instance_name=None):
    name = instance_name or "instance"
    status = "VALID" if result["valid"] else "INVALID"
    print(f"[{status}] {name}")
    print(
        f"- claimed cost: {solution['cost']:.3f} (optimal flag: {int(solution['is_optimal'])})"
    )
    print(f"- recomputed cost: {result['computed_cost']:.3f}")
    if not result["claimed_cost_matches"]:
        print("  note: claimed and computed costs differ")
    if result["invalid_edges"]:
        print(f"- invalid edges (node ids out of range): {result['invalid_edges']}")
    if result.get("duplicate_edges"):
        print(f"- duplicate edges: {result['duplicate_edges']}")
    if result["unreachable_sinks"]:
        print(f"- unreachable sink node ids: {result['unreachable_sinks']}")


def validate_solution(problem, solution, instance_name=None, emit_report=False):
    """
    Validate connectivity of a solution and compare claimed vs. computed cost.

    If emit_report is True, a short summary is printed.
    """
    num_sources = len(problem["sources"])
    num_sinks = len(problem["sinks"])
    total_nodes = num_sources + num_sinks

    adjacency, invalid_edges, duplicate_edges = _classify_edges(
        solution["edges"], total_nodes
    )
    reached = _reachable_from_sources(num_sources, adjacency, total_nodes)
    unreachable_sinks = _find_unreachable_sinks(num_sources, num_sinks, reached)

    computed_cost = compute_total_cost(
        problem,
        [
            edge
            for edge in solution["edges"]
            if edge not in invalid_edges and edge not in duplicate_edges
        ],
    )
    claimed_cost_matches = math.isclose(
        computed_cost, solution["cost"], rel_tol=1e-6, abs_tol=1e-9
    )
    valid = not invalid_edges and not unreachable_sinks and not duplicate_edges

    result = {
        "valid": valid,
        "unreachable_sinks": unreachable_sinks,
        "invalid_edges": invalid_edges,
        "duplicate_edges": duplicate_edges,
        "computed_cost": computed_cost,
        "claimed_cost_matches": claimed_cost_matches,
    }

    if emit_report:
        _print_report(result, solution, instance_name=instance_name)

    return result
