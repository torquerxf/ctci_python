# Given a binary tree, design an algorithm which creates a linked list of all nodes at each depth (e.g. if you have a tree with depth D, you'll have D linked lists.)
from binary_traversals import Node
from collections import deque

class LLNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None

    def append(self, data):
        node = LLNode(data)

        if self.head is None:
            self.head = node
            return
        n = self.head
        while n.next:
            n = n.next
        n.next = node

def list_of_depths(node):
    # App. - inorder traversal (dfs), we keep track of a current depth, and add it to linked list at that depth
    arr = []
    def inorder(node, d):
        if node is not None:
            inorder(node.left, d+1)
            while len(arr) <= d:
                arr.append(LinkedList())
            arr[d].append(node.data)
            inorder(node.right, d+1)
    
    inorder(node, 0)
    return arr

def bfs_lod(node):
    if not node:
        return []

    arr = []
    q = deque()
    q.append(node)

    while q:
        level_size = len(q)
        ll = LinkedList()

        for _ in range(level_size):
            node = q.popleft()
            ll.append(node.data)
            if node.left:
                q.append(node.left)
            if node.right:
                q.append(node.right)
        
        arr.append(ll)
    
    return arr
            

u = Node('U')
f = Node('F')
o = Node('O')
a = Node('A')
p = Node('P')
k = Node('K')
q = Node('Q')
o2 = Node('O')
x = Node('X')
r = Node('R')
u.left, u.right = f, o
f.left, f.right = a, p
o.right = k
a.left, a.right = q, o2
k.left, k.right = x, r

# arr = list_of_depths(u)
# Run BFS-based list of depths
arr = bfs_lod(u)

# Print results
for i, l in enumerate(arr):
    print(f"At depth {i}: ", end="")
    n = l.head
    while n:
        print(n.data, "->", sep='', end='')
        n = n.next
    print("\n---")