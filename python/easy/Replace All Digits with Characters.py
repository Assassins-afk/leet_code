class Solution:
    def replaceDigits(self, s: str) -> str:
        def shift(c, x):
            return chr(ord(c) + x)

        n = len(s)
        s = list(s)
        for i in range(n):
            if i % 2 == 1:
                s[i] = shift(s[i - 1], int(s[i]))

        return "".join(s)