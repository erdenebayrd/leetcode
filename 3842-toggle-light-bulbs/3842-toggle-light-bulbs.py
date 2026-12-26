class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = Counter(bulbs)
        result = []
        for index in count:
            if count[index] & 1:
                result.append(index)
        return sorted(result)