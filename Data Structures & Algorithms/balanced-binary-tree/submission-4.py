# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.balanced = True

        def depthL(root):
            if root == None:
                return 0

            l = depthL(root.left)
            r = depthL(root.right)

            print(abs(l-r))
            if abs(l-r) > 1:
                self.balanced = False
            return max(l,r) + 1

        res = depthL(root)
        return self.balanced
        