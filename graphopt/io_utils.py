from pathlib import Path

import numpy as np


def _parse_coordinates(lines, count, start_index):
    coords = []
    for idx in range(count):
        line_no = start_index + idx + 1  # +1 for 1-based human-friendly numbering
        try:
            x_str, y_str = lines[start_index + idx].split()
        except ValueError as exc:
            raise ValueError(
                f"Line {line_no}: expected two numbers for coordinates"
            ) from exc
        try:
            coords.append((float(x_str), float(y_str)))
        except ValueError as exc:
            raise ValueError(f"Line {line_no}: coordinates must be numeric") from exc
    return np.array(coords, dtype=float)


def load_problem(path):
    """Load a problem instance from the specified file."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Problem file not found: {file_path}")

    lines = [
        line.strip() for line in file_path.read_text().splitlines() if line.strip()
    ]
    if not lines:
        raise ValueError(f"Problem file is empty: {file_path}")

    try:
        num_sources_str, num_sinks_str = lines[0].split()
        num_sources = int(num_sources_str)
        num_sinks = int(num_sinks_str)
    except ValueError as exc:
        raise ValueError(
            "First line must contain two integers: number_of_sources number_of_sinks"
        ) from exc

    expected_lines = 1 + num_sources + num_sinks
    if len(lines) < expected_lines:
        raise ValueError(
            f"Problem file is missing coordinates: expected at least {expected_lines} lines, found {len(lines)}"
        )

    sources = _parse_coordinates(lines, num_sources, 1)
    sinks = _parse_coordinates(lines, num_sinks, 1 + num_sources)
    return {"sources": sources, "sinks": sinks}


def write_problem(path, problem):
    """Write a problem dict to disk in the expected format."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)
    sources = problem["sources"]
    sinks = problem["sinks"]
    lines = [f"{len(sources)} {len(sinks)}"]
    lines += [f"{x} {y}" for x, y in sources]
    lines += [f"{x} {y}" for x, y in sinks]
    file_path.write_text("\n".join(lines) + "\n")
    return file_path


def load_solution(path):
    """Load a solution from the specified file."""
    file_path = Path(path)
    if not file_path.exists():
        raise FileNotFoundError(f"Solution file not found: {file_path}")

    lines = [
        line.strip() for line in file_path.read_text().splitlines() if line.strip()
    ]
    if not lines:
        raise ValueError(f"Solution file is empty: {file_path}")

    try:
        cost_str, optimality_flag_str = lines[0].split()
        cost = float(cost_str)
        is_optimal = bool(int(optimality_flag_str))
    except ValueError as exc:
        raise ValueError(
            "First line must contain the cost and optimality flag (0 or 1)"
        ) from exc

    edges = []
    for idx, line in enumerate(lines[1:], start=2):
        parts = line.split()
        if len(parts) != 2:
            raise ValueError(f"Line {idx}: expected two integers for an edge")
        try:
            edges.append((int(parts[0]), int(parts[1])))
        except ValueError as exc:
            raise ValueError(f"Line {idx}: edges must be integer node ids") from exc

    return {"cost": cost, "is_optimal": is_optimal, "edges": edges}


def write_solution(path, solution):
    """Write a solution dict to disk in the expected format."""
    file_path = Path(path)
    file_path.parent.mkdir(parents=True, exist_ok=True)

    # normalize edges: sort endpoints within each edge, then sort list
    normalized_edges = [tuple(sorted((u, v))) for u, v in solution["edges"]]
    normalized_edges = sorted(normalized_edges)

    lines = [f"{solution['cost']} {int(solution['is_optimal'])}"]
    lines += [f"{u} {v}" for u, v in normalized_edges]
    file_path.write_text("\n".join(lines) + "\n")
    return file_path


def problem_path(repo_root, problem_name):
    return Path(repo_root) / "data" / problem_name


def solution_path(repo_root, problem_name, solution_variant):
    return Path(repo_root) / "solutions" / problem_name / solution_variant


def visualization_path(repo_root, problem_name, solution_variant, output_dir):
    base = output_dir if Path(output_dir).is_absolute() else Path(repo_root) / output_dir
    return base / problem_name / f"{solution_variant}.svg"


def make_output_paths(repo_root, problem_name, solution_variant, output_dir):
    sol_path = solution_path(repo_root, problem_name, solution_variant)
    vis_path = visualization_path(repo_root, problem_name, solution_variant, output_dir)
    return sol_path, vis_path


def load_instance(repo_root, problem_name, solution_variant=None):
    """Load a problem and optional solution by name."""
    prob = load_problem(problem_path(repo_root, problem_name))
    if solution_variant is None:
        return prob, None
    sol = load_solution(solution_path(repo_root, problem_name, solution_variant))
    return prob, sol
