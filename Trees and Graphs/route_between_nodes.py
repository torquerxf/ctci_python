# Given a directed graph, design an algorithm to find out whether there is a route between two nodes.

from collections import deque

def search(graph, start, end, visited):
    # App. - implement dfs
    if start is None:
        return False
    if start == end:
        return True
    
    visited[start] = True

    for node in graph[start]:
        if not visited[node]:
            if search(graph, node, end, visited):
                return True
    return False

def bfs_search(graph, start, end, marked):
    # App. - implement bfs
    queue = deque()
    queue.append(start)
    marked[start] = True
    while queue:
        node = queue.popleft()
        if node == end:
                return True
        for neighbor in graph[node]:
            if not marked[neighbor]:
                marked[neighbor] = True
                queue.append(neighbor)
    return False

# A → B → C → D
#     ↓
#     E → F

# G → H

graph = {
    'A': ['B'],
    'B': ['C', 'E'],
    'C': ['D'],
    'D': [],
    'E': ['F'],
    'F': [],
    'G': ['H'],
    'H': []
}
visited = dict.fromkeys(graph.keys(), False)

print(bfs_search(graph, 'A', 'F', visited))