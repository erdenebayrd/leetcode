class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        curr_max = -1
        bulbs = [0] * n
        for i in range(n):
            if lights[i] > 0:
                curr_max = max(curr_max, lights[i] + i)
            bulbs[i] = int(curr_max >= i)
        
        curr_min = n
        for i in range(n - 1, -1, -1):
            if lights[i] > 0:
                curr_min = min(curr_min, i - lights[i])
            bulbs[i] |= int(curr_min <= i)

        result = streak = 0
        for i in range(n):
            if bulbs[i] == 0:
                streak += 1
            else:
                result += streak // 3 + int(streak % 3 > 0)
                streak = 0
        result += streak // 3 + int(streak % 3 > 0)
        return result