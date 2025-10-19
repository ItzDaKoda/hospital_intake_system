class DoctorNode:
    def __init__(self, name):
        self.name = name
        self.left = None
        self.right = None


class DoctorTree:
    def __init__(self):
        self.root = None

    def _find(self, node, name):
        """Helper recursive search to locate a node by name."""
        if node is None:
            return None
        if node.name == name:
            return node
        left = self._find(node.left, name)
        if left:
            return left
        return self._find(node.right, name)

    def insert(self, parent_name, employee_name, side):
        """Insert a new DoctorNode under the specified parent on left or right."""
        parent = self._find(self.root, parent_name)
        if not parent:
            print(f"Error: Parent '{parent_name}' not found.")
            return False

        if side not in ("left", "right"):
            print(f"Error: Invalid side '{side}'. Must be 'left' or 'right'.")
            return False

        new_node = DoctorNode(employee_name)
        if side == "left":
            if parent.left is None:
                parent.left = new_node
            else:
                print(f"Error: Left side of '{parent_name}' already occupied.")
                return False
        else:
            if parent.right is None:
                parent.right = new_node
            else:
                print(f"Error: Right side of '{parent_name}' already occupied.")
                return False
        return True

    def preorder(self, node):
        if node is None:
            return []
        return [node.name] + self.preorder(node.left) + self.preorder(node.right)

    def inorder(self, node):
        if node is None:
            return []
        return self.inorder(node.left) + [node.name] + self.inorder(node.right)

    def postorder(self, node):
        if node is None:
            return []
        return self.postorder(node.left) + self.postorder(node.right) + [node.name]


# Test DoctorTree and DoctorNode classes here
if __name__ == "__main__":
    tree = DoctorTree()
    tree.root = DoctorNode("Dr. Croft")
    tree.insert("Dr. Croft", "Dr. Goldsmith", "right")
    tree.insert("Dr. Croft", "Dr. Phan", "left")
    tree.insert("Dr. Phan", "Dr. Carson", "right")
    tree.insert("Dr. Phan", "Dr. Morgan", "left")

    print(tree.preorder(tree.root))   # ["Dr. Croft", "Dr. Phan", "Dr. Morgan", "Dr. Carson", "Dr. Goldsmith"]
    print(tree.inorder(tree.root))    # ["Dr. Morgan", "Dr. Phan", "Dr. Carson", "Dr. Croft", "Dr. Goldsmith"]
    print(tree.postorder(tree.root))  # ["Dr. Morgan", "Dr. Carson", "Dr. Phan", "Dr. Goldsmith", "Dr. Croft"]

    # Edge case test
    tree.insert("Dr. Unknown", "Dr. New", "left")
    tree.insert("Dr. Phan", "Dr. Lee", "middle")


"""
Design Memo:
A tree is appropriate for the doctor structure because it naturally models hierarchical relationships.
Each doctor may supervise other doctors, creating a branching structure where each node has child nodes
that report to it. This allows efficient traversal for operations like retrieving all subordinates
or determining reporting paths.

Egineers might use preorder traversal when they need to process a node before its subordinates,
like printing a hierarchy. Inorder traversal is useful for sorted data processing, especially in binary
search trees. Postorder traversal is helpful when child data must be processed before the parent, such as
deleting a tree or computing cumulative values.

Heaps help simulate real-time systems like emergency intake because they maintain a priority queue where
the most urgent (lowest urgency score) patient can always be accessed first in constant time. As patients
arrive, the heap dynamically reorders itself, ensuring the highest-priority patients are always served first.
"""
