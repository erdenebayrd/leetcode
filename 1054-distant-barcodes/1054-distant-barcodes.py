import heapq

class Solution:
    def rearrangeBarcodes(self, barcodes: list[int]) -> list[int]:
        max_heap = []
        count = Counter(barcodes)
        for barcode in count:
            freq = count[barcode]
            heapq.heappush(max_heap, (-freq, barcode))
        
        result = []
        while max_heap:
            freq, barcode = heapq.heappop(max_heap)
            if not result or result[-1] != barcode:
                result.append(barcode)    
                freq += 1
            else:
                second_freq, second_barcode = heapq.heappop(max_heap)
                result.append(second_barcode)
                second_freq += 1
                if second_freq < 0:
                    heapq.heappush(max_heap, (second_freq, second_barcode))
            if freq < 0:
                heapq.heappush(max_heap, (freq, barcode))
        return result