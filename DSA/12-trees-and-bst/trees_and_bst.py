class TreeNode:
    def __init__(self, value, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right


def is_valid_bst(node, lower=None, upper=None):
    if node is None:
        return True
    if lower is not None and node.value <= lower:
        return False
    if upper is not None and node.value >= upper:
        return False
    return is_valid_bst(node.left, lower, node.value) and is_valid_bst(
        node.right, node.value, upper
    )


def main():
    valid_tree = TreeNode(8, TreeNode(3), TreeNode(10, TreeNode(9), TreeNode(14)))
    invalid_tree = TreeNode(8, TreeNode(3), TreeNode(10, TreeNode(7)))
    print(f"First tree is a BST: {is_valid_bst(valid_tree)}")
    print(f"Deep ordering violation is detected: {not is_valid_bst(invalid_tree)}")


if __name__ == "__main__":
    main()
