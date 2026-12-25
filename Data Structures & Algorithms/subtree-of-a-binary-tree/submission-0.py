# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def isSubtree(self, root: TreeNode | None, subRoot: TreeNode | None) -> bool:
        if not root and subRoot:
            return False
        if not subRoot and root:
            return False
        if not root and not subRoot:
            return True

        # def isSametree(p,q):
        #     if not p and not q:
        #     return True

        #     if p and q and p.val == q.val:
        #         return self.isSameTree(p.left,q.left) and self.isSameTree(p.right,q.right)
        #     return False
        
        if root and subRoot and root.val !=subRoot.val:
            return self.isSubtree(root.left,subRoot) or self.isSubtree(root.right,subRoot)
        
        if root and subRoot and root.val == subRoot.val:
            return self.isSubtree(root.left,subRoot.left) and self.isSubtree(root.right,subRoot.right)  
        return False  
            