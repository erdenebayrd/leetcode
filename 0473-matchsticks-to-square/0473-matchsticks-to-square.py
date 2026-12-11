class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        # time: O(n * 2 ^ n)
        # space: O(2 ^ n)
        # method: bitmask

        n = len(matchsticks)
        total = sum(matchsticks)
        if total % 4 != 0:
            return False
        
        length = total // 4
        bitmask = [None] * (1 << n)
        bitmask[0] = 0
        for mask in range(1 << n):
            if bitmask[mask] is None:
                continue

            for i in range(n):
                value = matchsticks[i]
                if (mask >> i) & 1 == 1 or bitmask[mask] + value > length:
                    continue
                bitmask[mask | (1 << i)] = (bitmask[mask] + value) % length
        return bitmask[(1 << n) - 1] == 0