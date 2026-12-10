from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        replacements = defaultdict(set)
        for u, v in mappings:
            replacements[u].add(v)
        
        def matched(left: int, right: int) -> bool:
            for i in range(left, right + 1):
                if s[i] != sub[i - left] and s[i] not in replacements[sub[i - left]]:
                    return False
            return True

        n = len(s)
        m = len(sub)
        for i in range(n):
            left = i
            right = i + m - 1
            if right >= n:
                break
            if matched(left, right):
                return True
        return False