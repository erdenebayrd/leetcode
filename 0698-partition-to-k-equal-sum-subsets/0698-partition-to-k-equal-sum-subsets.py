from functools import cache

class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        
        n = len(nums)
        total = sum(nums)
        m = total // k

        if m * k != total or max(nums) > m:
            return False

        @cache
        def solve(bitmask: int, current_sum: int) -> bool:
            if current_sum == 0 and bitmask == (1 << n) - 1:
                return True
            
            if current_sum == 0:
                return solve(bitmask, m)
            
            result = False
            for i in range(n):
                if (bitmask >> i) & 1:
                    continue
                
                result |= solve(bitmask | (1 << i), current_sum - nums[i])

            return result
        
        return solve(0, m)