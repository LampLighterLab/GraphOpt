from __future__ import annotations

from dataclasses import dataclass
from typing import List, Tuple

import numpy as np

Edge = Tuple[int, int]


@dataclass
class Problem:
    sources: np.ndarray  # shape (N, 2)
    sinks: np.ndarray  # shape (M, 2)

    @property
    def num_sources(self) -> int:
        return int(self.sources.shape[0])

    @property
    def num_sinks(self) -> int:
        return int(self.sinks.shape[0])

    @property
    def total_nodes(self) -> int:
        return self.num_sources + self.num_sinks

    @property
    def node_coordinates(self) -> np.ndarray:
        """Stacked coordinates for all nodes with sources first, sinks after."""
        return np.vstack([self.sources, self.sinks])


@dataclass
class Solution:
    cost: float
    is_optimal: bool
    edges: List[Edge]


@dataclass
class ValidationResult:
    valid: bool
    unreachable_sinks: List[int]
    invalid_edges: List[Edge]
    computed_cost: float
    claimed_cost_matches: bool
