class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        count = Counter(bulbs)
        bitmask = 0
        for index in count:
            if count[index] & 1:
                bitmask |= (1 << index)
        
        res = []
        while bitmask:
            last_bit = -bitmask & bitmask
            index = last_bit.bit_length() - 1
            res.append(index)
            bitmask -= last_bit
        
        return res