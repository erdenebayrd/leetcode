class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        # time: O(n)
        # space: O(1)
        # method: simulation
        n = len(nums)
        current_sum = 0
        total = sum(nums)
        index = min_diff = None
        for i in range(n):
            current_sum += nums[i]
            
            first = current_sum // (i + 1)
            second = 0
            if i < n - 1:
                second = (total - current_sum) // (n - 1 - i)
            diff = abs(first - second)
            if min_diff is None or min_diff > diff:
                min_diff = diff
                index = i
        return index