"""Shared helpers for solver implementations."""

def node_count(problem):
    return len(problem["sources"]) + len(problem["sinks"])


def source_ids(problem):
    return list(range(0, len(problem["sources"])))


def sink_ids(problem):
    start = len(problem["sources"])
    return list(range(start, start + len(problem["sinks"])))
