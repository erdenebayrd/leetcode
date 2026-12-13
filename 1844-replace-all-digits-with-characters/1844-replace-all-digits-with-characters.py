class Solution:
    def replaceDigits(self, s: str) -> str:
        result = list(s)
        n = len(result)

        for i in range(n):
            if i & 1:
                ch = result[i - 1]
                shift = int(result[i])
                result[i] = chr(ord(ch) + shift)

        return "".join(result)