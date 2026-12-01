# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        flat = []
        def search(node):
            if not node or len(flat) == k:
                return
            search(node.left)
            flat.append(node.val)
            search(node.right)
        search(root)
        print(flat)
        return flat[k - 1]
            

