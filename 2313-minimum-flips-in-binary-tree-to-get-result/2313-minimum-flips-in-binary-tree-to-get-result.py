# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def minimumFlips(self, root: TreeNode | None, result: bool) -> int:
        # time: O(n)
        # space: O(n)
        # method: DFS
        values = [False, True, "OR", "AND", "XOR", "NOT"]

        @functools.cache
        def dfs(node: TreeNode, desired: bool) -> int:
            if node.left is None and node.right is None: # leaf node
                return int(values[node.val] != desired)
            
            if values[node.val] == "NOT":
                if node.left:
                    return dfs(node.left, not desired)
                return dfs(node.right, not desired)
            
            if values[node.val] == "XOR":
                if desired:
                    result = dfs(node.left, True) + dfs(node.right, False)
                    result = min(result, dfs(node.left, False) + dfs(node.right, True))
                    return result
                result = dfs(node.left, True) + dfs(node.right, True)
                result = min(result, dfs(node.left, False) + dfs(node.right, False))
                return result
            
            if values[node.val] == "AND":
                if desired:
                    return dfs(node.left, True) + dfs(node.right, True)
                result = dfs(node.left, True) + dfs(node.right, False)
                result = min(result, dfs(node.left, False) + dfs(node.right, True))
                result = min(result, dfs(node.left, False) + dfs(node.right, False))
                return result
            
            if values[node.val] == "OR":
                if desired:
                    result = dfs(node.left, True) + dfs(node.right, False)
                    result = min(result, dfs(node.left, False) + dfs(node.right, True))
                    result = min(result, dfs(node.left, True) + dfs(node.right, True))
                    return result
                return dfs(node.left, False) + dfs(node.right, False)

        return dfs(root, result)
