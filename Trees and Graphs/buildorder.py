# You are given a list of projects and list of dependecies (which is a list of pairs of projects, where the second project is dependent of the first project.) All of a project's dependencies must be built before the project is. Find a build order that will allow the projects to be built. If there is no valid build order, return an error.
# EXAMPLE
# Input:
#   projects: a, b, c, d, e, f
#   dependencies: (a, d), (f, b), (b, d), (f, a), (d, c)
# Output: f, e, a, b, d, c

from collections import deque

def buildorder(graph):
    """Builds a valid order to build projects. 
    App.:
        look for the independent projects and do them first. We store the current no. of project dependencies in a dictionary in_degree. If in_degree of a project is zero at a step we add it to the queue. While popping the queue, we remove the project dependency from any project that requires that project, and update the queue.
    
    Args:
        Graph: dict()
    
    Returns:
        List: valid order
    """
    queue = deque()
    res = []
    in_degree = {p: 0 for p in graph}

    for l in graph.values():
        for val in l:
            in_degree[val] += 1

    for node, count in in_degree.items():
        if count == 0:
            queue.append(node)
    
    while queue:
        curr = queue.popleft()
        res.append(curr)
        for adj in graph[curr]:
            in_degree[adj] -= 1
            if in_degree[adj] == 0:
                queue.append(adj)

    # Detect cycle (invalid order)
    if len(res) != len(graph):
        raise ValueError("No valid build order (cyclic dependencies detected)")
    return res

projects = ['a','b', 'c', 'd', 'e', 'f', 'g']
dependencies = [('a', 'e'), ('b', 'a'), ('b', 'e'), ('c', 'a'), ('d', 'g'), ('f', 'a'), ('f', 'b'), ('f', 'c')]
graph = {p: [] for p in projects}
for x, y in dependencies:
    graph[x].append(y)

print(buildorder(graph))