from functools import cache

class Solution:
    def canPartitionKSubsets(self, nums: list[int], k: int) -> bool:
        
        n = len(nums)
        total = sum(nums)
        target_sum = total // k

        if target_sum * k != total or max(nums) > target_sum:
            return False

        submask_sum = [-1] * (1 << n)
        submask_sum[0] = 0
        
        for bitmask in range(1 << n):
            if submask_sum[bitmask] == -1:
                continue

            for i in range(n):
                if (bitmask >> i) & 1 or submask_sum[bitmask] + nums[i] > target_sum:
                    continue

                submask_sum[bitmask | (1 << i)] = (submask_sum[bitmask] + nums[i]) % target_sum
        
        return submask_sum[(1 << n) - 1] == 0