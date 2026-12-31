class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        f = defaultdict(int)
        for c in s: f[c] += 1
        arr = list(f.values())
        arr.sort(reverse = True)
        res = 0
        while len(arr) > k: res += arr.pop()
        return res