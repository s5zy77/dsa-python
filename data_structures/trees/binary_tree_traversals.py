class Node:
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


# --- Recursive Traversals ---
def inorder_recursive(root, res=None):
    if res is None:
        res = []
    if root:
        inorder_recursive(root.left, res)
        res.append(root.data)
        inorder_recursive(root.right, res)
    return res


def preorder_recursive(root, res=None):
    if res is None:
        res = []
    if root:
        res.append(root.data)
        preorder_recursive(root.left, res)
        preorder_recursive(root.right, res)
    return res


def postorder_recursive(root, res=None):
    if res is None:
        res = []
    if root:
        postorder_recursive(root.left, res)
        postorder_recursive(root.right, res)
        res.append(root.data)
    return res


# --- Iterative Traversals (Using Explicit Stack/Queue) ---
def inorder_iterative(root):
    res, stack = [], []
    curr = root
    while curr is not None or len(stack) > 0:
        while curr is not None:
            stack.append(curr)
            curr = curr.left
        curr = stack.pop()
        res.append(curr.data)
        curr = curr.right
    return res


def preorder_iterative(root):
    if root is None:
        return []
    res, stack = [], [root]
    while len(stack) > 0:
        node = stack.pop()
        res.append(node.data)
        if node.right:
            stack.append(node.right)
        if node.left:
            stack.append(node.left)
    return res


def postorder_iterative(root):
    if root is None:
        return []
    s1, s2, res = [root], [], []
    while len(s1) > 0:
        node = s1.pop()
        s2.append(node)
        if node.left:
            s1.append(node.left)
        if node.right:
            s1.append(node.right)
    while len(s2) > 0:
        res.append(s2.pop().data)
    return res


def level_order_iterative(root):
    if root is None:
        return []
    res, queue = [], [root]
    front = 0
    while front < len(queue):
        node = queue[front]
        front += 1
        res.append(node.data)
        if node.left:
            queue.append(node.left)
        if node.right:
            queue.append(node.right)
    return res


def height_recursive(root):
    if root is None:
        return 0
    lh = height_recursive(root.left)
    rh = height_recursive(root.right)
    return (lh if lh > rh else rh) + 1


if __name__ == "__main__":
    root = Node(1)
    root.left = Node(2)
    root.right = Node(3)
    root.left.left = Node(4)
    root.left.right = Node(5)

    print("Inorder   (Rec / Iter):", inorder_recursive(root), "/", inorder_iterative(root))
    print("Preorder  (Rec / Iter):", preorder_recursive(root), "/", preorder_iterative(root))
    print("Postorder (Rec / Iter):", postorder_recursive(root), "/", postorder_iterative(root))
    print("Level-Order (Iter):    ", level_order_iterative(root))
    print("Height:                ", height_recursive(root))