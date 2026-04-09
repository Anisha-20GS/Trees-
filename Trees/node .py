class Node:
    def __init__(self,data):
        self.data = data        #store value
        self.left = None        #left child
        self.right = None       #right child
#create single node
n1 = Node(10)
print(n1.data)