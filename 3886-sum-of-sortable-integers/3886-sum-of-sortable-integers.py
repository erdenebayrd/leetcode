class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        # time: O(n * d(n) + n log n) d(n) is number of divisors but it can be sqrt(n) at max
        # space: O(n log n)
        # method: prefix sum + sparse table
        n = len(nums)
        drops = [0] * n

        for i in range(1, n):
            drops[i] += drops[i - 1]
            if nums[i - 1] > nums[i]:
                drops[i] += 1

        def count_drops(left: int, right: int) -> int:
            if left >= right:
                return 0
            return drops[right] - drops[left]

        def is_sortable(length: int) -> bool: # O(n)
            for left in range(0, n, length):
                right = left + length - 1
                if count_drops(left, right) > 1 or (count_drops(left, right) == 1 and nums[right] > nums[left]):
                    return False
                prev_left, prev_right = left - length, right - length
                if prev_left >= 0 and get_max(prev_left, prev_right) > get_min(left, right):
                    return False
            return True
        
        def get_min(left: int, right: int) -> int:
            return min(nums[left: right + 1])

        
        def get_max(left: int, right: int) -> int:
            return max(nums[left: right + 1])
        
        divisors = []
        for k in range(1, n + 1):
            if n % k == 0:
                divisors.append(k)
        
        total = 0
        for k in divisors: # O(2 * sqrt(n))
            if is_sortable(k):
                total += k
        return total