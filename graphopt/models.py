from dataclasses import dataclass

import numpy as np

Edge = tuple[int, int]


@dataclass
class Problem:
    sources: np.ndarray  # shape (N, 2)
    sinks: np.ndarray  # shape (M, 2)

    @property
    def num_sources(self):
        return int(self.sources.shape[0])

    @property
    def num_sinks(self):
        return int(self.sinks.shape[0])

    @property
    def total_nodes(self):
        return self.num_sources + self.num_sinks

    @property
    def node_coordinates(self):
        """Stacked coordinates for all nodes with sources first, sinks after."""
        return np.vstack([self.sources, self.sinks])


@dataclass
class Solution:
    cost: float
    is_optimal: bool
    edges: list[Edge]


@dataclass
class ValidationResult:
    valid: bool
    unreachable_sinks: list[int]
    invalid_edges: list[Edge]
    computed_cost: float
    claimed_cost_matches: bool
