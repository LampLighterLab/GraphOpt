from pathlib import Path

from graphopt.generator import generate_problem
from graphopt.io_utils import write_problem

# --- Configuration ---
INSTANCES = [
    {
        "name": "gen_50_1000",
        "num_sources": 50,
        "num_sinks": 1000,
        "x_range": (0.0, 100.0),
        "y_range": (0.0, 100.0),
        "seed": 1,
    },
]
# ----------------------


def main():
    repo_root = Path(__file__).resolve().parent
    for cfg in INSTANCES:
        problem = generate_problem(
            cfg["num_sources"],
            cfg["num_sinks"],
            x_range=cfg.get("x_range", (-1.0, 1.0)),
            y_range=cfg.get("y_range", (-1.0, 1.0)),
            seed=cfg.get("seed"),
            distribution=cfg.get("distribution", "uniform"),
        )
        out_path = repo_root / "data" / cfg["name"]
        write_problem(out_path, problem)
        print(f"Wrote problem '{cfg['name']}' to {out_path}")


if __name__ == "__main__":
    main()
