from collections import defaultdict
from functools import cache

class Solution:
    def minTransfers(self, transactions: list[list[int]]) -> int:
        # # time: O(3 ^ n) n is number of different people
        # # space: O(2 ^ n)
        # # method: DP bitmask

        # n = 0
        # balance = defaultdict(int)
        # for from_user, to_user, amount in transactions:
        #     balance[from_user] += amount
        #     balance[to_user] -= amount
        #     n = max(n, max(from_user, to_user) + 1)

        # subsum = [0] * (1 << n)
        # for mask in range(1, 1 << n):
        #     last_bit = -mask & mask
        #     index = last_bit.bit_length() - 1
        #     subsum[mask] = subsum[mask ^ last_bit] + balance[index]
        
        # inf = float('inf')
        # dp = [inf] * (1 << n)
        # for mask in range(1, 1 << n):
        #     if subsum[mask] != 0:
        #         continue
            
        #     dp[mask] = min(dp[mask], mask.bit_count() - 1)
        #     submask = mask
        #     while submask:
        #         restmask = mask ^ submask
        #         dp[mask] = min(dp[mask], dp[restmask] + dp[submask])
        #         submask = (submask - 1) & mask
        
        # return dp[(1 << n) - 1]

        # time: O(n * 2 ^ n)
        # space: O(2 ^ n)
        # method: DP bitmask (finding max number of disjoint sets whose subsum equals 0)
        n = 0
        balance = defaultdict(int)
        for from_user, to_user, amount in transactions:
            balance[from_user] += amount
            balance[to_user] -= amount
            n = max(n, max(from_user, to_user))

        subsum = [0] * (1 << n)
        for mask in range(1, 1 << n):
            last_bit = -mask & mask
            user = last_bit.bit_length() - 1
            subsum[mask] = subsum[mask ^ last_bit] + balance[user]
        
        @cache
        def solve(bitmask: int) -> int:
            if bitmask == (1 << n) - 1:
                return 0
            
            result = 0
            for i in range(n):
                if (bitmask >> i) & 1:
                    continue
                
                result = max(result, solve(bitmask | (1 << i)) + int(subsum[bitmask | (1 << i)] == 0))
            return result
        
        return n - solve(0)