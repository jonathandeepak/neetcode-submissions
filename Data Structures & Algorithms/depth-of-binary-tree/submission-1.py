# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def maxDepth(self, root: Optional[TreeNode]) -> int:
        '''
        if root is null
            return 0
        initiaize deque(q) = [root]

        while q is not empty
            node = pop from q
            if node is not null
                check node left and add to q
                check node right and add to q
                in crement counter by 1

        return result
        '''
        if not root:
            return 0
        
        depth = 0
        q = deque([root])
        
        while q:
            for i in range(len(q)):
                node = q.popleft()
                if node.left:
                    q.append(node.left)
                if node.right:
                    q.append(node.right)
            depth += 1
        return depth
