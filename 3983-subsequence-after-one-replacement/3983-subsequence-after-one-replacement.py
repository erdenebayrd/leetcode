class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        if len(s) > len(t):
            return False

        if len(s) == 1:
            return True

        n = len(s)
        left = [len(t)] * n
        index = 0
        for i in range(len(t)):
            if index >= n:
                return True
            if s[index] == t[i]:
                left[index] = i
                index += 1
        
        right = [-1] * n
        index = n - 1
        for i in range(len(t) - 1, -1, -1):
            if s[index] == t[i]:
                right[index] = i
                index -= 1
        
        # print(left)
        # print(right)

        if 1 <= right[1] or left[n - 2] < len(t) - 1:
            return True
        
        for i in range(1, n - 1):
            if left[i - 1] + 1 < right[i + 1]:
                return True
        return False