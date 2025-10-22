# Design an algorithm and write code to find the first common ancestor of two nodes in a binary tree. Avoid storing additional nodes in a data structure. NOTE: This is not necessarily a binary search tree.

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.parent = None

def depth(node):
    depth = 0
    while node:
        node = node.parent
        depth += 1
    return depth

def common_ancestor(n1, n2):
    """Finds the common ancestor of two nodes of a binary tree.
    Assumed, parent link in provided.
    Args:
        Two nodes of a binary tree
    Returns:
        Common Ancestor of those two nodes
    """
    # move up until their parents are equal
    delta = depth(n1) - depth(n2) # difference in their depths
    # set first as the deeper one
    first = n1 if delta > 0 else n2
    second = n2 if delta > 0 else n1
    # first would travel the delta length first
    delta = abs(delta)
    while delta > 0 and first!=None:
        first = first.parent
        delta -= 1

    while first != second and first != None and second != None:
        first = first.parent
        second = second.parent

    return None if (first==None or second==None) else first

A = Node('A')
B = Node('B')
C = Node('C')
D = Node('D')
E = Node('E')

A.left, A.right = B, C
B.parent, C.parent = A, A
B.left, B.right = D, E
D.parent, E.parent = B, B

print(common_ancestor(D, E).data)  # → B
print(common_ancestor(D, C).data)  # → A
print(common_ancestor(E, C).data)  # → A
