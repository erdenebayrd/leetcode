class Solution:
    def possiblyEquals(self, s1: str, s2: str) -> bool:
        n = len(s1)
        m = len(s2)

        @cache
        def solve(i: int, j: int, c1: int, c2: int) -> bool:
            if i == n and j == m:
                return c1 == c2
            
            if i >= n and c1 == 0:
                return False
            
            if j >= m and c2 == 0:
                return False

            if c1 > 0 or c2 > 0:
                if c1 > 0 and c2 > 0:
                    c = min(c1, c2)
                    return solve(i, j, c1 - c, c2 - c)
                elif c1 > 0 and c2 == 0:
                    if 'a' <= s2[j] <= 'z':
                        return solve(i, j + 1, c1 - 1, 0)
                    else: # number
                        nums = [int(s2[j])]
                        if j + 1 < m and '0' <= s2[j + 1] <= '9':
                            nums.append(int(s2[j:j+2]))
                            if j + 2 < m and '0' <= s2[j + 2] <= '9':
                                nums.append(int(s2[j:j+3]))
                        res = False
                        for number in nums:
                            if number == 0:
                                continue    
                            res |= solve(i, j + int(log(number, 10)) + 1, c1, number)
                        return res
                elif c2 > 0 and c1 == 0:
                    if 'a' <= s1[i] <= 'z':
                        return solve(i + 1, j, 0, c2 - 1)
                    else: # number
                        nums = [int(s1[i])]
                        if i + 1 < n and '0' <= s1[i + 1] <= '9':
                            nums.append(int(s1[i:i+2]))
                            if i + 2 < n and '0' <= s1[i + 2] <= '9':
                                nums.append(int(s1[i:i+3]))
                        res = False
                        for number in nums:
                            if number == 0:
                                continue    
                            res |= solve(i + int(log(number, 10)) + 1, j, number, c2)
                        return res
            else:
                if 'a' <= s1[i] <= 'z' and 'a' <= s2[j] <= 'z':
                    if s1[i] != s2[j]:
                        return False
                    return solve(i + 1, j + 1, 0, 0)
                elif 'a' <= s1[i] <= 'z':
                    nums = [int(s2[j])]
                    if j + 1 < m and '0' <= s2[j + 1] <= '9':
                        nums.append(int(s2[j:j+2]))
                        if j + 2 < m and '0' <= s2[j + 2] <= '9':
                            nums.append(int(s2[j:j+3]))
                    res = False
                    for number in nums:
                        if number == 0:
                            continue    
                        res |= solve(i, j + int(log(number, 10)) + 1, c1, number)
                    return res
                elif 'a' <= s2[j] <= 'z':
                    nums = [int(s1[i])]
                    if i + 1 < n and '0' <= s1[i + 1] <= '9':
                        nums.append(int(s1[i:i+2]))
                        if i + 2 < n and '0' <= s1[i + 2] <= '9':
                            nums.append(int(s1[i:i+3]))
                    res = False
                    for number in nums:
                        if number == 0:
                            continue    
                        res |= solve(i + int(log(number, 10)) + 1, j, number, c2)
                    return res
                else: # both nums
                    nums1 = [int(s1[i])]
                    if i + 1 < n and '0' <= s1[i + 1] <= '9':
                        nums1.append(int(s1[i:i+2]))
                        if i + 2 < n and '0' <= s1[i + 2] <= '9':
                            nums1.append(int(s1[i:i+3]))
                    
                    nums2 = [int(s2[j])]
                    if j + 1 < m and '0' <= s2[j + 1] <= '9':
                        nums2.append(int(s2[j:j+2]))
                        if j + 2 < m and '0' <= s2[j + 2] <= '9':
                            nums2.append(int(s2[j:j+3]))
                    
                    res = False
                    for num1 in nums1:
                        if num1 == 0:
                            continue
                        for num2 in nums2:
                            if num2 == 0:
                                continue
                            res |= solve(i + int(log(num1, 10)) + 1, j + int(log(num2, 10)) + 1, num1, num2)  

                    return res
        
        res = solve(0, 0, 0, 0)
        solve.cache_clear()
        return res