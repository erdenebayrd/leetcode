# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def evaluateTree(self, root: TreeNode | None) -> bool:
        
        def dfs(node: TreeNode) -> bool:
            if node.val <= 1:
                return node.val == 1
            
            if node.left and node.right:
                left_value = dfs(node.left)
                right_value = dfs(node.right)
                if node.val == 2:
                    return left_value or right_value
                return left_value and right_value
            elif node.left:
                return dfs(node.left)
            elif node.right:
                return dfs(node.right)
            else:
                pass
                
        
        return dfs(root)