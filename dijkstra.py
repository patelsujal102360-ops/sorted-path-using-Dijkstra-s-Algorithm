# dijkstra.py
from data import cities, weights, treasures

# --- Helper: find all possible paths recursively ---
def find_all_paths(graph, start, end, path=[]):
    path = path + [start]
    if start == end:
        return [path]
    if start not in graph:
        return []
    paths = []
    for node in graph[start]:
        if node not in path:
            newpaths = find_all_paths(graph, node, end, path)
            for newpath in newpaths:
                paths.append(newpath)
    return paths

# --- Helper: calculate total distance for a given path ---
def calculate_cost(path):
    total_cost = 0
    for i in range(len(path) - 1):
        total_cost += weights.get((path[i], path[i+1])) or weights.get((path[i+1], path[i])) or 0
    return total_cost

# --- Helper: calculate total treasure along a path ---
def calculate_treasure(path):
    return sum(treasures.get(city, 0) for city in path)

# --- Main function ---
def get_routes_and_shortest(start, end):
    all_paths = find_all_paths(cities, start, end)
    results = []

    for path in all_paths:
        cost = calculate_cost(path)
        treasure = calculate_treasure(path)
        results.append({
            "path": path,
            "cost": cost,
            "treasure": treasure
        })

    # Sort by cost (shortest first)
    results.sort(key=lambda x: x["cost"])

    # Return top 4 routes and highlight shortest
    shortest = results[0] if results else None
    top_routes = results[:4]

    return top_routes, shortest
