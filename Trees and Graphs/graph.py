class Node:
    def __init__(self, name):
        self.name = name
        self.children = [] # list of nodes

class Graph:
    def __init__(self):
        self.nodes = [] # list of nodes
    
    def display(self):
        for node in self.nodes:
            print(node.name, ':', node.children)

graph = Graph()
for i in range(7):
    node = Node(i)
    graph.nodes.append(node)

graph.nodes[0].children.append(1)
graph.nodes[1].children.append(2)
graph.nodes[2].children.extend([0,3])
graph.nodes[3].children.append(2)
graph.nodes[4].children.append(6)
graph.nodes[5].children.append(4)
graph.nodes[6].children.append(5)
graph.display()