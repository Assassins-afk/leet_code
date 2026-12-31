class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        dep = [0] * n
        for a, b in edges:
            dep[b] |= (1 << a)

        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):
            if dp[mask] == -1: continue
            pos = mask.bit_count() + 1
            for i in range(n):
                if mask & (1 << i) == 0 and (dep[i] & mask) == dep[i]:
                    nmask = mask | (1 << i)
                    dp[nmask] = max(dp[nmask], dp[mask] + score[i] * pos)

        return dp[-1]