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

        inf = float('inf')

        def iterate(s: str):
            if '(' not in s:
                yield int(s)
                return
            
            is_positive = 1
            current_number = inf
            for ch in s:
                if ch == '(' or ch == ')':
                    if current_number != inf:
                        yield current_number * is_positive
                    yield ch
                    current_number = inf
                    is_positive = 1
                elif ch == '-':
                    is_positive = -1
                else:
                    if current_number == inf:
                        current_number = int(ch)
                    else:
                        current_number = current_number * 10 + int(ch)
        
        node = TreeNode()
        stack = [node]
        for ch in iterate(s):
            if ch == '(':
                node = TreeNode()
                if stack[-1].left is None:
                    stack[-1].left = node
                else:
                    stack[-1].right = node
                stack.append(node)
            elif ch == ')':
                stack.pop()
            else: # number
                stack[-1].val = ch
        
        return stack[-1]