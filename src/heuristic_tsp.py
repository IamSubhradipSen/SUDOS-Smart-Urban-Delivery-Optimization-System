def heuristic_tsp(distance_matrix, nodes, start=0):
    remaining = set(nodes)
    remaining.remove(start)

    if not remaining:
        return [start, start], 0

    first = min(remaining, key=lambda x: distance_matrix[start][x])
    tour = [start, first, start]
    remaining.remove(first)

    while remaining:
        best_node = None
        best_position = None
        best_increase = float('inf')

        for node in remaining:
            for i in range(len(tour) - 1):
                a = tour[i]
                b = tour[i + 1]
                increase = (
                    distance_matrix[a][node]
                    + distance_matrix[node][b]
                    - distance_matrix[a][b]
                )

                if increase < best_increase:
                    best_increase = increase
                    best_node = node
                    best_position = i + 1

        tour.insert(best_position, best_node)
        remaining.remove(best_node)

    total_cost = 0
    for i in range(len(tour) - 1):
        total_cost += distance_matrix[tour[i]][tour[i + 1]]

    return tour, total_cost