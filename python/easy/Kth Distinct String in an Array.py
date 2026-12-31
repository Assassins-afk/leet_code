class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        fm = defaultdict(int)
        for s in arr: fm[s] += 1

        for key, v in fm.items():
            if v != 1: continue
            k -= 1
            if k == 0: return key

        return ''