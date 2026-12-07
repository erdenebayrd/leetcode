# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def str2tree(self, s: str) -> Optional[TreeNode]:
        # time: O(n)
        # space: O(n)
        # method: stack/DFS
        if not s:
            return None

        if "(" not in s:
            return TreeNode(int(s))

        current_number = None
        sign = 1
        stack = [TreeNode()]

        for token in s:
            if token == '-':
                sign = -1
            elif token == '(' or token == ')':
                if current_number:
                    stack[-1].val = sign * current_number
                    current_number = None
                    sign = 1
                
                if token == '(':
                    node = TreeNode()
                    if not stack[-1].left:
                        stack[-1].left = node
                    else:
                        stack[-1].right = node
                    
                    stack.append(node)
                else:
                    stack.pop()
            else: # number
                if not current_number:
                    current_number = 0
                current_number = current_number * 10 + int(token)
            
        assert len(stack) == 1

        return stack[-1]