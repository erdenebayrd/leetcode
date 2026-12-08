from functools import cache

class Solution:
    def minimumXORSum(self, nums1: list[int], nums2: list[int]) -> int:
        # time: O(n ^ 2 * 2 ^ n)
        # space: O(n * 2 ^ n)
        # method: bitmask DP
        
        n = len(nums1)
        
        @cache
        def calc(index: int, bitmask: int) -> int:
            if index >= n:
                return 0
            
            result = None
            for i in range(n):
                if (bitmask >> i) & 1:
                    continue
                
                cost = calc(index + 1, bitmask | (1 << i)) + (nums1[index] ^ nums2[i])
                if result is None or result > cost:
                    result = cost
            return result
        
        return calc(0, 0)
                