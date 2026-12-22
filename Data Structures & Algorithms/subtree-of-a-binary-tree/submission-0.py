# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:   
    def isSubtree(self, root: Optional[TreeNode], subRoot: Optional[TreeNode]) -> bool:
        if subRoot == None:
            return True

        if root == None:
            return False

        def sameTree(tree1, tree2):
            if tree1 == None or tree2 == None:
                return tree1 == tree2
            if tree1.val != tree2.val:
                return False
            return sameTree(tree1.left, tree2.left) and sameTree(tree1.right, tree2.right)

        if sameTree(root, subRoot):
            return True
        else:
            return self.isSubtree(root.left, subRoot) or self.isSubtree(root.right, subRoot)