from config import SMALL_GRAPH_FILE, DELIVERY_REQUEST_FILE, RESULTS_FILE
from src.graph_builder import load_graph, load_delivery_requests
from src.simulator import run_simulation
from src.visualizer import draw_graph, draw_route
import os


def save_results(results, file_path):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)

    with open(file_path, "w") as f:
        f.write("SUDOS - Smart Urban Delivery Optimization System\n")
        f.write("=" * 60 + "\n\n")

        f.write("Agent Assignments:\n")
        for agent, deliveries in results["assignments"].items():
            f.write(f"Agent {agent + 1}: {deliveries}\n")

        f.write("\n--- GREEDY RESULTS ---\n")
        for agent, data in results["greedy"].items():
            f.write(f"Agent {agent + 1}: Route={data['route']} Cost={data['cost']} Runtime={data['runtime']:.6f}s\n")

        f.write("\n--- DP RESULTS ---\n")
        for agent, data in results["dp"].items():
            f.write(f"Agent {agent + 1}: Route={data['route']} Cost={data['cost']} Runtime={data['runtime']:.6f}s\n")

        f.write("\n--- HEURISTIC RESULTS ---\n")
        for agent, data in results["heuristic"].items():
            f.write(f"Agent {agent + 1}: Route={data['route']} Cost={data['cost']} Runtime={data['runtime']:.6f}s\n")


def main():
    graph = load_graph(SMALL_GRAPH_FILE)
    request_data = load_delivery_requests(DELIVERY_REQUEST_FILE)

    depot = request_data["depot"]
    deliveries = request_data["deliveries"]
    num_agents = request_data["agents"]

    results, all_pairs = run_simulation(graph, depot, deliveries, num_agents)

    print("\nSUDOS Simulation Complete!\n")
    print("Assignments:")
    for agent, nodes in results["assignments"].items():
        print(f"Agent {agent + 1}: {nodes}")

    print("\nGreedy Results:")
    for agent, data in results["greedy"].items():
        print(f"Agent {agent + 1}: Route={data['route']} Cost={data['cost']} Runtime={data['runtime']:.6f}s")

    print("\nDP Results:")
    for agent, data in results["dp"].items():
        print(f"Agent {agent + 1}: Route={data['route']} Cost={data['cost']} Runtime={data['runtime']:.6f}s")

    print("\nHeuristic Results:")
    for agent, data in results["heuristic"].items():
        print(f"Agent {agent + 1}: Route={data['route']} Cost={data['cost']} Runtime={data['runtime']:.6f}s")

    save_results(results, RESULTS_FILE)

    draw_graph(graph)

    for agent, data in results["greedy"].items():
        draw_route(
            data["route"],
            graph,
            title=f"Agent {agent + 1} Greedy Route",
            file_path=f"outputs/graphs/agent_{agent + 1}_greedy.png"
        )


if __name__ == "__main__":
    main()