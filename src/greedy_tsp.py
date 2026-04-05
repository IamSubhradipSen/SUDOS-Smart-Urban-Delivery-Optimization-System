def greedy_tsp(distance_matrix, nodes, start=0):
    unvisited = set(nodes)
    if start in unvisited:
        unvisited.remove(start)

    route = [start]
    current = start
    total_cost = 0

    while unvisited:
        next_node = min(unvisited, key=lambda node: distance_matrix[current][node])
        total_cost += distance_matrix[current][next_node]
        route.append(next_node)
        current = next_node
        unvisited.remove(next_node)

    total_cost += distance_matrix[current][start]
    route.append(start)

    return route, total_cost