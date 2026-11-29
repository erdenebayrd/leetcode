# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def findDistance(self, root: TreeNode | None, p: int, q: int) -> int:
        # time: O(n)
        # space: O(n)
        # method: lca
        if p == q:
            return 0

        def find_node(node: TreeNode, value: int, path: list):
            if not node:
                return
            
            path.append(node.val)
            if value == node.val:
                trace[value] = set(path[:])
            
            find_node(node.left, value, path)
            find_node(node.right, value, path)
            path.pop()

        trace = defaultdict(set)
        find_node(root, p, [])
        find_node(root, q, [])
        distance = len(trace[p]) + len(trace[q])
        for node in trace[p]:
            if node in trace[q]:
                distance -= 2
        return distance