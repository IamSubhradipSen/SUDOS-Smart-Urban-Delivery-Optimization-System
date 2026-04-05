from src.dijkstra import dijkstra
from src.greedy_tsp import greedy_tsp
from src.dp_tsp import dp_tsp
from src.heuristic_tsp import heuristic_tsp
from src.assignment import round_robin_assignment
from src.metrics import measure_runtime


def compute_all_pairs_shortest_paths(graph):
    all_pairs = {}

    for node in graph:
        dist, _ = dijkstra(graph, node)
        all_pairs[node] = dist

    return all_pairs


def run_simulation(graph, depot, deliveries, num_agents):
    all_pairs = compute_all_pairs_shortest_paths(graph)

    assignments = round_robin_assignment(deliveries, num_agents)

    results = {
        "assignments": assignments,
        "greedy": {},
        "dp": {},
        "heuristic": {}
    }

    for agent, assigned_nodes in assignments.items():
        if not assigned_nodes:
            continue

        nodes = [depot] + assigned_nodes

        greedy_result, greedy_time = measure_runtime(greedy_tsp, all_pairs, nodes, depot)
        heuristic_result, heuristic_time = measure_runtime(heuristic_tsp, all_pairs, nodes, depot)

        if len(nodes) <= 12:
            dp_result, dp_time = measure_runtime(dp_tsp, all_pairs, nodes, depot)
        else:
            dp_result, dp_time = (["Too Large"], float("inf")), float("inf")

        results["greedy"][agent] = {
            "route": greedy_result[0],
            "cost": greedy_result[1],
            "runtime": greedy_time
        }

        results["heuristic"][agent] = {
            "route": heuristic_result[0],
            "cost": heuristic_result[1],
            "runtime": heuristic_time
        }

        results["dp"][agent] = {
            "route": dp_result[0] if isinstance(dp_result, tuple) else dp_result,
            "cost": dp_result[1] if isinstance(dp_result, tuple) else None,
            "runtime": dp_time
        }

    return results, all_pairs