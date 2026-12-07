class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # time: O(n)
        # space: O(1)
        # method: greedy
        n = len(hamsters)
        cost = index = 0
        while index < n:
            if hamsters[index] == 'H':
                if index + 1 < n and hamsters[index + 1] == '.':
                    cost += 1
                    index += 3
                elif index - 1 >= 0 and hamsters[index - 1] == '.':
                    cost += 1
                    index += 1
                else:
                    return -1
            else:
                index += 1
        return cost