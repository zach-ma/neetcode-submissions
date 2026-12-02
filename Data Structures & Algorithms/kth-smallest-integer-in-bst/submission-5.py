# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def kthSmallest(self, root: Optional[TreeNode], k: int) -> int:
        '''my soln: recursive dfs
        '''
        # flat = []
        # def search(node):
        #     if not node or len(flat) == k:
        #         return
        #     search(node.left)
        #     flat.append(node.val)
        #     search(node.right)
        # search(root)
        # return flat[k - 1]
        '''neet: iterative dfs
        '''
        n = 0
        stack = []
        cur = root
        while stack or cur:
            while cur:
                stack.append(cur)
                cur = cur.left
            
            cur = stack.pop()
            n += 1
            if n == k:
                return cur.val
            
            cur = cur.right # CRITICAL!!! hard to understand
        


