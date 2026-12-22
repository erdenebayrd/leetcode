class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        count = Counter(s)
        if len(count) <= k:
            return 0
        return sum(sorted(count.values())[:len(count) - k])