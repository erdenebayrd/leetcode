from collections import defaultdict

class Solution:
    def minTransfers(self, transactions: list[list[int]]) -> int:
        # time: O(3 ^ n) n is number of different people
        # space: O(2 ^ n)
        # method: DP bitmask

        n = 0
        balance = defaultdict(int)
        for from_user, to_user, amount in transactions:
            balance[from_user] += amount
            balance[to_user] -= amount
            n = max(n, max(from_user, to_user) + 1)

        subsum = [0] * (1 << n)
        for mask in range(1, 1 << n):
            last_bit = -mask & mask
            index = last_bit.bit_length() - 1
            subsum[mask] = subsum[mask ^ last_bit] + balance[index]
        
        inf = float('inf')
        dp = [inf] * (1 << n)
        for mask in range(1, 1 << n):
            if subsum[mask] != 0:
                continue
            
            dp[mask] = min(dp[mask], mask.bit_count() - 1)
            submask = mask
            while submask:
                restmask = mask ^ submask
                dp[mask] = min(dp[mask], dp[restmask] + dp[submask])
                submask = (submask - 1) & mask
        
        return dp[(1 << n) - 1]