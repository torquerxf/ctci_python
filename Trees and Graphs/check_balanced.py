# Implement a function to check if a binary tree is balanced. For the purposes of this question, a balanced tree is defined to be a tree such that the heights of the two subtress of any node never differ by more than one.

from binary_traversals import Node
def balanced(node):
    # app. - something recursive. for each node, we check the left height and right height, if they differ by more than 1, we return false.
    def check(node):
        """
        Returns:
                True/False, height
        """
        if not node:
            return True, 0
        left_balanced, left_height = check(node.left)
        right_balanced, right_height = check(node.right)

        if not left_balanced or not right_balanced or abs(left_height-right_height)>1:
            return False, 1+max(left_height, right_height)
        
        return True, 1+max(left_height, right_height)

    return check(node)[0]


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
# f.left, f.right = a, p
o.right = k
# a.left, a.right = q, o2
k.left, k.right = x, r

print(balanced(u))