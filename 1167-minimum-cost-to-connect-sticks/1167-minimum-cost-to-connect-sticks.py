import heapq

class Solution:
    def connectSticks(self, sticks: list[int]) -> int:
        # time: O(n log n)
        # space: O(n)
        # method: greedy

        min_heap = sticks[:]
        heapq.heapify(min_heap)
        cost = 0
        while len(min_heap) > 1:
            value = heapq.heappop(min_heap)
            value += heapq.heappop(min_heap)
            heapq.heappush(min_heap, value)
            cost += value
        return cost