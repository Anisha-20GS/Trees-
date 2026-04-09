class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
root=node("A")
root.left=node("B")
root.right=node("C")
if root.left.left is None and root.left.right is None:
    print(root.left.data,"is a leaf node")
if root.right.right is None and root.right.left is None:
    print(root.right.data,"is a leaf node")