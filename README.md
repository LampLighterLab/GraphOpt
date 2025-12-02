# Network Optimization

Consider a network optimization with sinks and sources; every sink needs to be on a network with at least one source. The optimization problem is to find a network with the lowest cost, where the cost is the sum of the edges of the network. Each problem instance is defined in a datafile with the following format:

```
number_of_sources_N number_of_sinks_M
first_source_x first_source_y
...
N_source_x
first_sink_x first_sink_y
...
M_sink_x M_sink_y
```
for example
```
1 3
0 0
0 4
1 4
-1 4
```
means we have 1 source and 3 sinks. The source is at the origin (0, 0), and the sinks are at (0, 4), (1, 3), and (-1, 3).

Solutions should be returned with, on the first line, the computed cost of the network and a boolean (0, 1) indicating if the solution is known to be optimal. Nodes are zero-indexed with sources first (0..N-1) followed by sinks (N..N+M-1). Then add one line per edge with the start and end node ids. For example, a possible solution for the above example could be

```
6 1
0 1
1 2
1 3
```

## Quick start

1. Install dependencies (Python 3.14). With `uv`:
   ```
   uv venv --python 3.14 .venv
   source .venv/bin/activate
   uv pip install -e .
   ```
   or with pip: `python -m pip install -e .`
2. Validate and visualize an instance/solution pair. Set `PROBLEM_NAME` and `SOLUTION_VARIANT` in `validate.py` (solutions live in `solutions/<problem>/<variant>`), then run:
   ```
   python validate.py
   ```
   An SVG is written to `visualizations/<problem>/<variant>.svg` (unless you disable saving).
3. Generate a solution with a selected solver and visualize it. Set `PROBLEM_NAME`, `SOLUTION_VARIANT`, `DISPLAY_VISUAL`, `SAVE_VISUAL`, `OUTPUT_DIR`, and `SOLVER_NAME` in `main.py`, then run:
   ```
   python main.py
   ```
   This writes a new solution file to `solutions/<problem>/<variant>` and a visualization in `visualizations/<problem>/<variant>.svg`. Available solver names are listed in `solvers/__init__.py` (via `solver_names()`).

## Initial tasks

- Create a visualization of the solution
- Create a module of utilities to check solutions
  - check if solution is valid (are sink nodes on a network to at least one source)
  - calculate cost of the network
- Implement a dynamic programming solver
