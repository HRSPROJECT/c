class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None

def insert(root, data):
    if root is None:
        return Node(data)
    if data < root.data:
        root.left = insert(root.left, data)
    elif data > root.data:
        root.right = insert(root.right, data)
    return root

def search(root, key):
    if root is None:
        return False
    if root.data == key:
        return True
    if key < root.data:
        return search(root.left, key)
    return search(root.right, key)

def find_min(root):
    current = root
    while current.left is not None:
        current = current.left
    return current

def delete(root, key):
    if root is None:
        return root
    if key < root.data:
        root.left = delete(root.left, key)
    elif key > root.data:
        root.right = delete(root.right, key)
    else:
        if root.left is None and root.right is None:
            return None
        elif root.left is None:
            return root.right
        elif root.right is None:
            return root.left
        else:
            temp = find_min(root.right)
            root.data = temp.data
            root.right = delete(root.right, temp.data)
    return root

def display(root):
    if root is not None:
        display(root.left)
        print(root.data, end=" ")
        display(root.right)

root = None
for value in [50, 30, 70, 20, 40, 60, 80]:
    root = insert(root, value)

print("BST (Inorder):")
display(root)

for key in (40, 90):
    print(f"\n{key} is {'found' if search(root, key) else 'not found'} in the BST.")

for key in (20, 30, 50):
    root = delete(root, key)
    print(f"\nBST after deleting {key}:")
    display(root)
print()
