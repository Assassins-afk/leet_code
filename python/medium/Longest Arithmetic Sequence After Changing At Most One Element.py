class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        n = len(nums)
        p = [[1, 0]] * n
        s = [[1, 0]] * n

        for i in range(1, n):
            dif = nums[i] - nums[i - 1]
            if dif == p[i - 1][1]: p[i] = [p[i - 1][0] + 1, dif]
            else: p[i] = [2, dif]

        for i in range(n - 2, -1, -1):
            dif = nums[i + 1] - nums[i]
            if dif == s[i + 1][1]: s[i] = [s[i + 1][0] + 1, dif]
            else: s[i] = [2, dif]

        res = 1
        for i in range(n):
            if i > 0: res = max(res, p[i - 1][0] + 1)
            if i < n - 1: res = max(res, s[i + 1][0] + 1)
            if i > 0 and i < n - 1:
                d = nums[i + 1] - nums[i - 1]
                if d % 2 != 0: continue
                targetd = d // 2
                left = p[i - 1][0] if targetd == p[i - 1][1] else 1
                right = s[i + 1][0] if targetd == s[i + 1][1] else 1
                res = max(res, left + 1 + right)

        return res