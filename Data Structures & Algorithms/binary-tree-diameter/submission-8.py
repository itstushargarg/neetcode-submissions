# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    maxLength = 0
    def diameterOfBinaryTree(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        
        leftDepth = self.findDepth(root.left)
        rightDepth = self.findDepth(root.right)
        print(leftDepth, rightDepth)
        self.maxLength = max(leftDepth+rightDepth, self.maxLength)
        self.diameterOfBinaryTree(root.left)
        self.diameterOfBinaryTree(root.right)
        return self.maxLength



    def findDepth(self, root: Optional[TreeNode]) -> int:
        if root == None:
            return 0
        
        return 1 + max(self.findDepth(root.left), self.findDepth(root.right))
        

