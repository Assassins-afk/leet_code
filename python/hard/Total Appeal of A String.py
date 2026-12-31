class Solution:
    def appealSum(self, s: str) -> int:
        last = {}
        total = 0
        cur = 0
        for i, ch in enumerate(s):
            prev = last.get(ch, -1)
            cur += i - prev
            total += cur
            last[ch] = i
        return total