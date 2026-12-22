class Solution:
    def buildTree(self, preorder, inorder):
        inorder_map = {
            val: i for i, val in enumerate(inorder)
        }
        pre_idx = 0

        def build(left, right):
            nonlocal pre_idx

            if left >= right:
                return None

            root = preorder[pre_idx]
            pre_idx += 1

            mid = inorder_map[root]

            return TreeNode(
                root,
                build(left, mid),
                build(mid + 1, right)
            )

        return build(0, len(inorder))