class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        
        nums.sort()
        number = int(1e5)
        res = abs(nums[0] * nums[1])
        res = max(res, abs(nums[-1] * nums[-2]))
        res = max(res, abs(nums[0] * nums[-1]))
        return res * number
