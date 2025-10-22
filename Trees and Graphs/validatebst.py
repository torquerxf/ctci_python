# Implement function to check if a binary tree is a binary search tree.
def validatebst(node):
    # inorder traversal
    if not node:
        return True
    validatebst(node.left)
    visit(node)
    validatebst(node.right)