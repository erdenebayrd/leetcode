class Solution:
    def makesquare(self, matchsticks: list[int]) -> bool:
        # # time: O(n * 2 ^ n)
        # # space: O(2 ^ n)
        # # method: bitmask

        # n = len(matchsticks)
        # total = sum(matchsticks)
        # if total % 4 != 0:
        #     return False
        
        # length = total // 4
        # bitmask = [None] * (1 << n)
        # bitmask[0] = 0
        # for mask in range(1 << n):
        #     if bitmask[mask] is None:
        #         continue

        #     for i in range(n):
        #         value = matchsticks[i]
        #         if (mask >> i) & 1 == 1 or bitmask[mask] + value > length:
        #             continue
        #         bitmask[mask | (1 << i)] = (bitmask[mask] + value) % length
        # return bitmask[(1 << n) - 1] == 0

        # time: O(3 ^ n)
        # space: O(2 ^ n)
        # method: DP bitmask
        total = sum(matchsticks)
        length = total // 4
        if length * 4 != total:
            return False

        n = len(matchsticks)
        dp = [[False] * (1 << n) for _ in range(4)]
        sub_sum = [0] * (1 << n)
        for mask in range(1, 1 << n):
            last_bit = -mask & mask
            index = last_bit.bit_length() - 1
            sub_sum[mask] = sub_sum[mask ^ last_bit] + matchsticks[index]
        
        # base case to build 1 side of 4
        for mask in range(1 << n):
            dp[1][mask] = sub_sum[mask] == length
        
        for side in range(2, 4):
            for mask in range(1 << n):
                if sub_sum[mask] != side * length:
                    continue
                # iterate through submask of mask
                submask = mask
                while submask:
                    rest_submask = submask ^ mask
                    dp[side][mask] |= (dp[1][submask] & dp[side - 1][rest_submask])
                    submask = (submask - 1) & mask
        return any(dp[3])