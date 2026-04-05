from functools import lru_cache

def dp_tsp(distance_matrix, nodes, start=0):
    n = len(nodes)
    index_map = {node: i for i, node in enumerate(nodes)}
    reverse_map = {i: node for i, node in enumerate(nodes)}

    start_idx = index_map[start]

    @lru_cache(None)
    def tsp(mask, pos):
        if mask == (1 << n) - 1:
            return distance_matrix[reverse_map[pos]][start], [reverse_map[pos], start]

        min_cost = float('inf')
        best_path = []

        for city in range(n):
            if mask & (1 << city) == 0:
                current_node = reverse_map[pos]
                next_node = reverse_map[city]
                cost, path = tsp(mask | (1 << city), city)
                total_cost = distance_matrix[current_node][next_node] + cost

                if total_cost < min_cost:
                    min_cost = total_cost
                    best_path = [current_node] + path

        return min_cost, best_path

    cost, path = tsp(1 << start_idx, start_idx)
    return path, cost