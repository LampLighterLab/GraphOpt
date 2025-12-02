import math

import numpy as np

from graphopt.validation import compute_total_cost


def minimum_spanning_forest_source_rooted(problem):
    """
    Minimum-cost forest where each component contains at most one source.
    Uses a Kruskal-style pass with a source-count guard.
    """
    coords = np.vstack([problem["sources"], problem["sinks"]])
    n_sources = len(problem["sources"])
    n = len(coords)
    if n == 0:
        return {"edges": [], "is_optimal": True, "cost": 0.0}

    # Build all edges with Euclidean weights
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            w = float(np.linalg.norm(coords[i] - coords[j]))
            edges.append((w, i, j))
    edges.sort(key=lambda x: x[0])

    parent = list(range(n))
    src_count = [1 if i < n_sources else 0 for i in range(n)]

    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    forest_edges = []
    for w, u, v in edges:
        ru, rv = find(u), find(v)
        if ru == rv:
            continue
        if src_count[ru] + src_count[rv] > 1:
            # would merge two sources; skip
            continue
        # union
        parent[rv] = ru
        src_count[ru] += src_count[rv]
        forest_edges.append((u, v))
        if len(forest_edges) == n - 1:
            break

    cost = compute_total_cost(problem, forest_edges)
    return {"edges": forest_edges, "is_optimal": True, "cost": cost}
