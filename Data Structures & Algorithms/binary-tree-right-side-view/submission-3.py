# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if not root:
            return []
        output = []
        q = deque([[root, 0]])
        prev = [None, -1]
        while q:
            node, level = q.popleft()
            if prev[1] != level and prev[0]:
                output.append(prev[0].val)
            prev = [node, level]
            if node.left:
                q.append([node.left, level+1])
            if node.right:
                q.append([node.right, level+1])
        output.append(prev[0].val)
        return output
