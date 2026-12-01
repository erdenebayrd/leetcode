class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        low, high = 0, int(1e10)
        def count(k):
            return k // a + k // b + k // c - k // lcm(a, b) - k // lcm(a, c) - k // lcm(b, c) + k // lcm(a, b, c)
        
        while low + 1 < high:
            mid = (low + high) // 2
            if count(mid) >= n:
                high = mid
            else:
                low = mid
        return high
