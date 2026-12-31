class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n = len(nums)
        res = 0

        for i in range(n):
            mn = inf
            mx = -inf
            for j in range(i, n):
                mn = min(mn, nums[j])
                mx = max(mx, nums[j])
                res += mx - mn

        return res