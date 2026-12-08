from functools import cache

class Solution:
    def minimumXORSum(self, nums1: list[int], nums2: list[int]) -> int:
        # time: O(n * 2 ^ n)
        # space: O(n * 2 ^ n)
        # method: bitmask DP
        
        n = len(nums1)
        
        @cache
        def calc(bitmask: int) -> int:
            index = bitmask.bit_count()
            if index >= n:
                return 0

            result = float('inf')
            for i in range(n):
                if (bitmask >> i) & 1:
                    continue
                
                result = min(result, calc(bitmask | (1 << i)) + (nums1[index] ^ nums2[i]))

            return result
        
        return calc(0)
                