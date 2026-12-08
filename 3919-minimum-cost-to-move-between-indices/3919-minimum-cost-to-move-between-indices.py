class Solution:
    def minCost(self, nums: list[int], queries: list[list[int]]) -> list[int]:
        # time: O(n)
        # space: O(n)
        # method: prefix sum
        n = len(nums)
        diff = [0] * (n - 1)
        for i in range(1, n):
            diff[i - 1] = nums[i] - nums[i - 1]
        
        cost_next = diff + [0]
        cost_prev = [0] + diff
        cost_next[0] = 1
        cost_prev[n - 1] = 1
        for i in range(1, n - 1):
            if nums[i] - nums[i - 1] <= nums[i + 1] - nums[i]: # left neighbor is closest
                cost_prev[i] = 1
            else: # right neighbor is closest
                cost_next[i] = 1

        for i in range(1, n):
            cost_next[i] += cost_next[i - 1]
            cost_prev[i] += cost_prev[i - 1]

        def range_sum(left: int, right: int, arr_ref: list) -> int:
            if left == 0:
                return arr_ref[right]
            return arr_ref[right] - arr_ref[left - 1]

        result = []
        for left, right in queries:
            cost = 0
            if left == right:
                result.append(cost)
                continue
            if left < right: # we would use cost_next
                cost = range_sum(left, right - 1, cost_next)
            else: # cost_prev would be used
                cost = range_sum(right + 1, left, cost_prev)
            result.append(cost)

        return result