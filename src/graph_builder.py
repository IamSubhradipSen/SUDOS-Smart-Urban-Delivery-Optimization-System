import json
import random

def load_graph(file_path):
    with open(file_path, "r") as f:
        data = json.load(f)

    graph = {}
    for node, neighbors in data.items():
        graph[int(node)] = [(int(nei), int(weight)) for nei, weight in neighbors]
    return graph


def load_delivery_requests(file_path):
    with open(file_path, "r") as f:
        return json.load(f)


def generate_random_graph(num_nodes=20, edge_probability=0.3, min_weight=1, max_weight=15):
    graph = {i: [] for i in range(num_nodes)}

    for i in range(num_nodes):
        for j in range(i + 1, num_nodes):
            if random.random() < edge_probability:
                weight = random.randint(min_weight, max_weight)
                graph[i].append((j, weight))
                graph[j].append((i, weight))

    return graph


def save_graph(graph, file_path):
    serializable_graph = {
        str(node): [[neighbor, weight] for neighbor, weight in neighbors]
        for node, neighbors in graph.items()
    }

    with open(file_path, "w") as f:
        json.dump(serializable_graph, f, indent=2)