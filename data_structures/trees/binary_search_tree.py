class BSTNode:
    def __init__(self, key):
        self.key = key
        self.left = None
        self.right = None


class BinarySearchTree:
    def __init__(self):
        self.root = None

    # --- Insert (Recursive & Iterative) ---
    def insert_recursive(self, root, key):
        if root is None:
            return BSTNode(key)
        if key < root.key:
            root.left = self.insert_recursive(root.left, key)
        elif key > root.key:
            root.right = self.insert_recursive(root.right, key)
        return root

    def insert_iterative(self, key):
        new_node = BSTNode(key)
        if self.root is None:
            self.root = new_node
            return
        curr, parent = self.root, None
        while curr is not None:
            parent = curr
            if key < curr.key:
                curr = curr.left
            elif key > curr.key:
                curr = curr.right
            else:
                return
        if key < parent.key:
            parent.left = new_node
        else:
            parent.right = new_node

    # --- Search (Recursive & Iterative) ---
    def search_recursive(self, root, key):
        if root is None or root.key == key:
            return root
        if key < root.key:
            return self.search_recursive(root.left, key)
        return self.search_recursive(root.right, key)

    def search_iterative(self, key):
        curr = self.root
        while curr is not None:
            if curr.key == key:
                return curr
            curr = curr.left if key < curr.key else curr.right
        return None

    # --- Delete (Handles 0, 1, and 2 children) ---
    def _min_value_node(self, node):
        curr = node
        while curr.left is not None:
            curr = curr.left
        return curr

    def delete_recursive(self, root, key):
        if root is None:
            return root
        if key < root.key:
            root.left = self.delete_recursive(root.left, key)
        elif key > root.key:
            root.right = self.delete_recursive(root.right, key)
        else:
            if root.left is None:
                return root.right
            if root.right is None:
                return root.left
            succ = self._min_value_node(root.right)
            root.key = succ.key
            root.right = self.delete_recursive(root.right, succ.key)
        return root

    def inorder(self, root, res=None):
        if res is None:
            res = []
        if root:
            self.inorder(root.left, res)
            res.append(root.key)
            self.inorder(root.right, res)
        return res


if __name__ == "__main__":
    bst = BinarySearchTree()
    for val in [50, 30, 70, 20, 40, 60, 80]:
        bst.root = bst.insert_recursive(bst.root, val)

    print("BST Inorder:", bst.inorder(bst.root))
    print("Search 40 (Iter):", bst.search_iterative(40) is not None)
    print("Search 99 (Rec): ", bst.search_recursive(bst.root, 99) is not None)

    bst.root = bst.delete_recursive(bst.root, 50)
    print("After deleting root 50:", bst.inorder(bst.root))