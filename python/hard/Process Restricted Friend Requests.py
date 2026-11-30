class UF:
    def __init__(self, n):
        self.p = {i: i for i in range(n)}

    def find(self, x):
        if self.p[x] != x:
            self.p[x] = self.find(self.p[x])
        return self.p[x]

    def union(self, a, b):
        pa = self.find(a)
        pb = self.find(b)
        self.p[pa] = pb

class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        uf = UF(n)
        res = []
        for a, b in requests:
            pa = uf.find(a)
            pb = uf.find(b)
            valid = True
            for r1, r2 in restrictions:
                pr1 = uf.find(r1)
                pr2 = uf.find(r2)
                if (pa == pr1 and pb == pr2) or (pa == pr2 and pb == pr1):
                    valid = False
                    break
            if valid:
                uf.union(a, b)
                res.append(True)
            else:
                res.append(False)
        return res