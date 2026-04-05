def round_robin_assignment(deliveries, num_agents):
    assignments = {i: [] for i in range(num_agents)}

    for idx, delivery in enumerate(deliveries):
        agent = idx % num_agents
        assignments[agent].append(delivery)

    return assignments


def balanced_assignment(deliveries, num_agents):
    assignments = {i: [] for i in range(num_agents)}
    deliveries_sorted = sorted(deliveries)

    for idx, delivery in enumerate(deliveries_sorted):
        agent = idx % num_agents
        assignments[agent].append(delivery)

    return assignments