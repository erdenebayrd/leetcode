class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        # time: O(n) n is len of s
        # space: O(1)
        # method: simulation

        n = len(s)
        def is_same(i: int, j: int) -> bool:
            if n - i >= len(words[j]):
                k = 0
                while i < n and k < len(words[j]) and words[j][k] == s[i]:
                    i += 1
                    k += 1
                
                return k == len(words[j])

            return False

        
        i = 0
        j = 0
        while i < n and j < len(words):
            if not is_same(i, j):
                return False
            i += len(words[j])
            j += 1
        
        return i == n