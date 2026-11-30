class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)
        INF = float('inf')
        
        divisors = [[] for _ in range(n + 1)]
        for length in range(2, n + 1):
            for d in range(1, length):
                if length % d == 0:
                    divisors[length].append(d)
        
        def cost_to_semi_pal(i, j):
            L = j - i + 1
            if L == 1:
                return INF
            best = INF
            for d in divisors[L]:
                total = 0
                for g in range(d):
                    group = []
                    p = i + g
                    while p <= j:
                        group.append(s[p])
                        p += d
                    lo, hi = 0, len(group) - 1
                    while lo < hi:
                        if group[lo] != group[hi]:
                            total += 1
                        lo += 1
                        hi -= 1
                best = min(best, total)
            return best
        
        cost = [[INF] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                cost[i][j] = cost_to_semi_pal(i, j)
        
        dp = [[INF] * (n + 1) for _ in range(k + 1)]
        dp[0][0] = 0
        
        for t in range(1, k + 1):
            for end in range(1, n + 1):
                for start in range(end - 1):
                    if dp[t-1][start] == INF:
                        continue
                    c = cost[start][end - 1]
                    if c == INF:
                        continue
                    if dp[t-1][start] + c < dp[t][end]:
                        dp[t][end] = dp[t-1][start] + c
        
        return dp[k][n]