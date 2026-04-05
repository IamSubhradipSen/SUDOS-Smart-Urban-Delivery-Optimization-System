import networkx as nx
import matplotlib.pyplot as plt
import os

def draw_graph(graph, file_path="outputs/graphs/city_graph.png"):
    G = nx.Graph()

    for node in graph:
        for neighbor, weight in graph[node]:
            G.add_edge(node, neighbor, weight=weight)

    pos = nx.spring_layout(G, seed=42)
    labels = nx.get_edge_attributes(G, 'weight')

    plt.figure(figsize=(10, 7))
    nx.draw(G, pos, with_labels=True, node_color='lightblue', node_size=800, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    plt.title("City Graph")
    plt.savefig(file_path)
    plt.close()


def draw_route(route, graph, title="Route", file_path="outputs/graphs/route.png"):
    G = nx.Graph()

    for node in graph:
        for neighbor, weight in graph[node]:
            G.add_edge(node, neighbor, weight=weight)

    pos = nx.spring_layout(G, seed=42)
    labels = nx.get_edge_attributes(G, 'weight')

    plt.figure(figsize=(10, 7))
    nx.draw(G, pos, with_labels=True, node_color='lightgray', node_size=800, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=labels)

    route_edges = [(route[i], route[i + 1]) for i in range(len(route) - 1)]
    nx.draw_networkx_edges(G, pos, edgelist=route_edges, width=3)

    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    plt.title(title)
    plt.savefig(file_path)
    plt.close()