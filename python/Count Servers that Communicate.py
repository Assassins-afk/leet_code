class Solution:
    def countServers(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])


        rows = defaultdict(set)
        cols = defaultdict(set)

        for i in range(n):
            for j in range(m):
                if grid[i][j]:
                    rows[i].add(j)
                    cols[j].add(i)

        res = 0
        for i in range(n):
            for j in range(m):
                if grid[i][j] and (len(rows[i]) > 1 or len(cols[j]) > 1):
                    res += 1

        return res