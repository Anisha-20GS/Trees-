class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
root=node(12)
root.left=node(5)
root.right=node(10)
if root.left.left is None and root.left.right is None:
    print(root.left.data,"is a leaf node")
if root.right.right is None and root.right.left is None:
    print(root.right.data,"is a leaf node")