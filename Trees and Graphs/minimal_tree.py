# Given a sorted (increasing order) array with unique integer elements, write an algorithm to create a binary search tree with minimal height
import binary_traversals as bt
class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

# bst => left <= n < right
def createBST(arr, start, end):
    if end < start:
        return None
    mid = (start+end)//2
    root = Node(arr[mid])
    root.left = createBST(arr, start, mid-1)
    root.right = createBST(arr, mid+1, end)
    return root

arr = [0, 1, 2, 3, 4, 5, 6]
root = createBST(arr, 0, len(arr)-1)
bt.preorder(root)