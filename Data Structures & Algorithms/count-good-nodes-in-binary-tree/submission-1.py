# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def goodNodes(self, root: TreeNode) -> int:
        self.res = 0
        
        def check(curr, max_prev):
            if not curr:
                return

            if curr.val >= max_prev:
                self.res += 1
            
            max_prev = max(curr.val, max_prev)

            check(curr.left, max_prev)
            check(curr.right, max_prev)
        
        check(root, float("-inf"))
        return self.res
