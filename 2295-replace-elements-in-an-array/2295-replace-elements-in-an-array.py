class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {}
        n = len(nums)
        for i in range(n):
            pos[nums[i]] = i
        
        for old, new in operations:
            index = pos[old]
            del pos[old]
            pos[new] = index
        
        result = [0] * n
        for value in pos:
            index = pos[value]
            result[index] = value
        return result