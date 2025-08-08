# Example usage and demonstration

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right
        
        # Preprocessing attributes
        self.min_val = val  # Minimum value in subtree
        self.max_val = val  # Maximum value in subtree
        self.sum_val = val  # Sum of all values in subtree
        self.count = 1      # Count of nodes in subtree (needed for average)

def create_sample_bst():
    """
    Create a sample BST:
           10
          /  \
         5    15
        / \   / \
       3   7 12  18
    """
    root = TreeNode(10)
    root.left = TreeNode(5)
    root.right = TreeNode(15)
    root.left.left = TreeNode(3)
    root.left.right = TreeNode(7)
    root.right.left = TreeNode(12)
    root.right.right = TreeNode(18)

    return root

def range_sum_bst(root: TreeNode, low: int, high: int):
    if not root:
        return (0, 0)
    
    if root.val < low:
        return range_sum_bst(root.right, low, high)
    
    if root.val > high:
        return range_sum_bst(root.left, low, high)

    count = 0
    sumt = 0
    if low <= root.val <= high:
        count += 1
        sumt += root.val

    lcount, lsum = range_sum_bst(root.left, low, high)
    rcount, rsum = range_sum_bst(root.right, low, high)


    return (count + lcount + rcount, sumt + lsum + rsum)
    
tree = create_sample_bst()
count, sumT = range_sum_bst(tree, 7, 15)
print(f"avg={sumT/count}")
