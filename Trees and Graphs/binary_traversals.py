class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
def visit(node):
    print(node.data, end=' ')

def inorder(node):
    if node is not None:
        inorder(node.left)
        visit(node)
        inorder(node.right)

def preorder(node):
    if node is not None:
        visit(node)
        preorder(node.left)
        preorder(node.right)

def postorder(node):
    if node is not None:
        postorder(node.left)
        postorder(node.right)
        visit(node)

# EXAMPLE
root = Node(0)
a = Node(1)
b = Node(2)
c = Node(3)
d = Node(4)
e = Node(5)
#         root
#       /      \
#     a         b
#   /   \      /
# c      d    e
root.left, root.right = a, b
a.left, a.right = c, d
b.left= e
# inorder(root)
# print()
# preorder(root)
# print()
# postorder(root)