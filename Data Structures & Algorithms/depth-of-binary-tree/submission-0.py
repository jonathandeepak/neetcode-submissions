# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        # root = root
        # counter = 0
        # if root.left:
        #     counter += 1
        # elif not root.left:
        #     counter += 0

        # if root.right:
        #     counter +=1
        # elif not root.right:
        #     counter += 0
        
        # self.maxDepth(root.left)
        # self.maxDepth(root.right)
    
        # return counter
        if not root:
            return 0
        return 1 +max(self.maxDepth(root.left), self.maxDepth(root.right))