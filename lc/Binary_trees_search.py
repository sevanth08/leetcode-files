class Tree_Node():
    def __init__(self,val,left = None,right = None):
        self.val = val
        self.left = left
        self.right = right
    def __str__(self):
        return str(self.val)
A = Tree_Node(1)
B = Tree_Node(2)
C = Tree_Node(3)
D = Tree_Node(4)
E = Tree_Node(5)
F = Tree_Node(10)
G = Tree_Node(15)

#          1
#      2         3
#    4   5    10  15


A.left = B
A.right = C
B.right = E
B.left = D
C.left = F
C.right = G

'''def pre_order(node):
    if not node:
        return
    pre_order(node.left)
    pre_order(node.right)
    print(node, end="  ")
pre_order(A)'''

def pre_order_iterated(node):
    stk = [node]
    while stk:
        node = stk.pop()
        print(node)
        if node.right: stk.append(node.right)
        if node.left: stk.append(node.left)
pre_order_iterated(A)

#for finding max_depth
#if root is None:   
#   return 0
# #return 1+ (maxDepth(root.left),max_Depth(root.right))
#
#
#