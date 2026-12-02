class BPlusNode:
    def __init__(self, leaf=False):
        self.leaf = leaf
        self.keys = []
        self.children = []
        self.next = None  # Leaf-level linked list pointer


class BPlusTree:
    def __init__(self, order=3):
        self.root = BPlusNode(leaf=True)
        self.order = order

    def search(self, key):
        curr = self.root
        while not curr.leaf:
            i = 0
            while i < len(curr.keys) and key >= curr.keys[i]:
                i += 1
            curr = curr.children[i]
        return key in curr.keys

    def insert(self, key):
        root = self.root
        if len(root.keys) == self.order - 1:
            new_root = BPlusNode(leaf=False)
            new_root.children.append(root)
            self._split_child(new_root, 0)
            self.root = new_root
        self._insert_non_full(self.root, key)

    def _split_child(self, parent, idx):
        order = self.order
        child = parent.children[idx]
        new_node = BPlusNode(leaf=child.leaf)
        mid = (order - 1) // 2

        if child.leaf:
            new_node.keys = child.keys[mid:]
            child.keys = child.keys[:mid]
            new_node.next = child.next
            child.next = new_node
            parent.keys.insert(idx, new_node.keys[0])
        else:
            up_key = child.keys[mid]
            new_node.keys = child.keys[mid + 1 :]
            child.keys = child.keys[:mid]
            new_node.children = child.children[mid + 1 :]
            child.children = child.children[: mid + 1]
            parent.keys.insert(idx, up_key)

        parent.children.insert(idx + 1, new_node)

    def _insert_non_full(self, node, key):
        if node.leaf:
            i = 0
            while i < len(node.keys) and node.keys[i] < key:
                i += 1
            node.keys.insert(i, key)
        else:
            i = 0
            while i < len(node.keys) and key >= node.keys[i]:
                i += 1
            if len(node.children[i].keys) == self.order - 1:
                self._split_child(node, i)
                if key >= node.keys[i]:
                    i += 1
            self._insert_non_full(node.children[i], key)

    def display_leaves(self):
        curr = self.root
        while not curr.leaf:
            curr = curr.children[0]
        leaves = []
        while curr is not None:
            leaves.append(curr.keys)
            curr = curr.next
        print("B+ Tree Leaf Chain:", leaves)


if __name__ == "__main__":
    bpt = BPlusTree(order=3)
    for k in [5, 15, 25, 35, 45, 55, 40]:
        bpt.insert(k)
    bpt.display_leaves()
    print("Search 35:", bpt.search(35))
    print("Search 99:", bpt.search(99))