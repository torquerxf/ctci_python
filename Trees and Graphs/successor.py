# write an algorithm to find the 'next' node (i.e. inorder successor) of a given node in a binary search tree. You may assume that each node has a link to its parent.

class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None
        self.parent = None

def left_most_child(node):
    """Finds the leftmost (minimum) node in the right subtree."""
    while node and node.left:
        node = node.left
    return node

def inorderSucc(node):
    """Finds the next node in the inorder traversal of tree.
    App.:
        inorder => left->current->right,
        - if the node has a right subtree, the answer is the leftmost node in the right subtree
        - if node has no right subtree, go up the ancestors till we find a node that is left child of its parent. The parent is the sucessor.
        
    Args:
        node: data, next
    Returns:
        next node
    """
    if node is None:
        return None
    
    if node.right:
        return left_most_child(node.right)
    else:
        current = node
        parent = current.parent
        while parent and parent.right == current:
            current = parent
            parent = parent.parent
        return parent

#     20
#    /  \
#   10   30
#  / \
# 5   15
#    /  \
#   13   17

root = Node(20)
node10 = Node(10)
node30 = Node(30)
node5 = Node(5)
node15 = Node(15)
node13 = Node(13)
node17 = Node(17)


# Set up BST links
root.left, root.right = node10, node30
node10.parent, node30.parent = root, root
node10.left, node10.right = node5, node15
node5.parent, node15.parent = node10, node10
node15.left, node15.right = node13, node17
node13.parent, node17.parent = node15, node15

# Test
test_node = node5
succ = inorderSucc(test_node)
if succ:
    print(f"Successor of {test_node.data} is {succ.data}")
else:
    print(f"Successor of {test_node.data} does not exist")