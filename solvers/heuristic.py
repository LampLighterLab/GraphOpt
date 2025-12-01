import numpy as np

from graphopt.validation import compute_total_cost
from .utils import source_ids, sink_ids


def _solution(edges, is_optimal=False):
    return {
        "edges": edges,
        "is_optimal": is_optimal,
        "cost": None,  # to be filled by caller
    }


def connect_all_to_first_source(problem):
    """Baseline: connect every sink to the first source."""
    src_id = 1
    edges = [(src_id, sink_id) for sink_id in sink_ids(problem)]
    cost = compute_total_cost(problem, edges)
    return {"edges": edges, "is_optimal": False, "cost": cost}


def greedy_nearest_source(problem):
    """For each sink, connect to its nearest source (in Euclidean distance)."""
    sources = problem["sources"]
    edges = []
    for sink_idx, sink in enumerate(problem["sinks"]):
        sink_node_id = len(sources) + sink_idx + 1
        # find nearest source
        distances = np.linalg.norm(sources - sink, axis=1)
        nearest_src_idx = int(np.argmin(distances))
        edges.append((nearest_src_idx + 1, sink_node_id))
    cost = compute_total_cost(problem, edges)
    return {"edges": edges, "is_optimal": False, "cost": cost}


def greedy_nearest_neighbor(problem):
    """
    Grow a tree starting from all sources by repeatedly connecting the closest
    sink (or unconnected source) to the current tree.
    """
    sources = problem["sources"]
    sinks = problem["sinks"]
    all_coords = np.vstack([sources, sinks])
    total_nodes = len(all_coords)

    connected = set(source_ids(problem))
    edges = []

    while len(connected) < total_nodes:
        best_edge = None
        best_dist = float("inf")
        for u in connected:
            u_coord = all_coords[u - 1]
            for v in range(1, total_nodes + 1):
                if v in connected:
                    continue
                v_coord = all_coords[v - 1]
                dist = float(np.linalg.norm(u_coord - v_coord))
                if dist < best_dist:
                    best_dist = dist
                    best_edge = (u, v)
        if best_edge is None:
            break
        edges.append(best_edge)
        connected.add(best_edge[1])

    cost = compute_total_cost(problem, edges)
    return {"edges": edges, "is_optimal": False, "cost": cost}
