"""Shared helpers for solver implementations."""

def node_count(problem):
    return len(problem["sources"]) + len(problem["sinks"])


def source_ids(problem):
    return list(range(1, len(problem["sources"]) + 1))


def sink_ids(problem):
    start = len(problem["sources"]) + 1
    return list(range(start, start + len(problem["sinks"])))
