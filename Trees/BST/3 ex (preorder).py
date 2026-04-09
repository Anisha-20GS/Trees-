class node:
    def __init__(self,data):
        self.data=data
        self.left=None
        self.right=None
def preorder(root):
    if root:
        print(root.data,end=" ")
        preorder(root.left)
        preorder(root.right)
root6=node(10)
root6.left=node(3)
root6.right=node(16)
root6.left.left=node(1)
root6.left.right=node(6)
root6.right.right=node(14)
print("postorder traversal(numbers):")
preorder(root6)
print("\n")