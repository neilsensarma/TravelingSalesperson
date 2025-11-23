"""
summarize_ls.py
We summarize all Local Search (LS) runs by computing, for each dataset and cutoff:
    - number of LS runs
    - average runtime
    - average solution quality
    - whether every run produced a full tour
"""

import os
import sys
import csv
from collections import defaultdict


def parse_sol_file(sol_path):
    """
    We parse one .sol file and return (cost, runtime, is_full_tour).
    """
    with open(sol_path, "r") as f:
        lines = [line.strip() for line in f if line.strip()]

    if len(lines) < 2:
        raise ValueError(f"Unexpected format in {sol_path}")

    cost = float(lines[0])
    tour_str = lines[1]
    runtime = float(lines[2]) if len(lines) >= 3 else None
    vertices = [int(x) for x in tour_str.split(",")]
    if len(vertices) < 2:
        is_full_tour = False
    else:
        start = vertices[0]
        end = vertices[-1]
        body = vertices[:-1]
        n = len(body)

        expected_set = set(range(1, n + 1))
        is_full_tour = (
            start == end
            and len(body) == n
            and set(body) == expected_set
        )
    return cost, runtime, is_full_tour

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 summarize_ls.py <path_to_Output_folder>", file=sys.stderr)
        sys.exit(1)

    output_folder = sys.argv[1]

    # We group results by (dataset, cutoff):
    stats = defaultdict(list)
    for fname in os.listdir(output_folder):
        if not fname.endswith(".sol"):
            continue

        parts = fname.split("_")
        if len(parts) < 4:
            continue

        instance = parts[0]
        alg = parts[1]
        cutoff = parts[2]

        # Flag since we only care about LS files
        if alg != "LS":
            continue

        sol_path = os.path.join(output_folder, fname)
        try:
            cost, runtime, is_full_tour = parse_sol_file(sol_path)
        except Exception as e:
            print(f"Warning: could not parse {sol_path}: {e}", file=sys.stderr)
            continue

        key = (instance, cutoff)
        stats[key].append((cost, runtime, is_full_tour))

    writer = csv.writer(sys.stdout)
    writer.writerow(
        ["Dataset", "Cutoff", "NumRuns", "AvgTime", "AvgSolQuality", "AllFullTours"]
    )
    for (instance, cutoff), records in sorted(stats.items()):
        num_runs = len(records)
        if num_runs == 0:
            continue

        total_time = 0.0
        total_cost = 0.0
        all_full = True

        for cost, runtime, is_full in records:
            if runtime is not None:
                total_time += runtime
            total_cost += cost
            if not is_full:
                all_full = False

        avg_time = total_time / num_runs
        avg_cost = total_cost / num_runs
        writer.writerow(
            [
                instance,
                cutoff,
                num_runs,
                f"{avg_time:.6f}",
                f"{avg_cost:.0f}",
                "Y" if all_full else "N",
            ]
        )

if __name__ == "__main__":
    main()
