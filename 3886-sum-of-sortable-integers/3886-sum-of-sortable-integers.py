class Solution:
    def sortableIntegers(self, nums: list[int]) -> int:
        # time: O(n * sqrt(n) + n log n)
        # space: O(n)
        # method: prefix sum + sparse table
        n = len(nums)
        drops = [0] * n
        m = n.bit_length()
        sparse_table_max = [[0] * m for _ in range(n)]
        sparse_table_min = [[0] * m for _ in range(n)]
        
        for i in range(n):
            sparse_table_max[i][0] = nums[i]
            sparse_table_min[i][0] = nums[i]
        
        for i in range(1, m):
            for j in range(n):
                sparse_table_max[j][i] = sparse_table_max[j][i - 1]
                sparse_table_min[j][i] = sparse_table_min[j][i - 1]
                next_index = j + (1 << (i - 1))
                if next_index >= n:
                    continue
                sparse_table_max[j][i] = max(sparse_table_max[j][i - 1], sparse_table_max[next_index][i - 1])
                sparse_table_min[j][i] = min(sparse_table_min[j][i - 1], sparse_table_min[next_index][i - 1])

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
            length = right - left + 1
            i = length.bit_length() - 1
            return min(sparse_table_min[left][i], sparse_table_min[right - (1 << i) + 1][i])

        
        def get_max(left: int, right: int) -> int:
            length = right - left + 1
            i = length.bit_length() - 1
            return max(sparse_table_max[left][i], sparse_table_max[right - (1 << i) + 1][i])
        
        divisors = []
        for k in range(1, n + 1):
            if n % k == 0:
                divisors.append(k)
        
        total = 0
        for k in divisors: # O(2 * sqrt(n))
            if is_sortable(k):
                total += k
        return total