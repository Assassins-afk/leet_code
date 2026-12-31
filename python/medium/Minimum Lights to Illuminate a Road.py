class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n + 1)
        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i - v)] += 1
                diff[min(n, i + v + 1)] -= 1
        cover = dark = res = 0
        for d in diff[:n]:
            cover += d
            dark = 0 if cover else dark + 1
            res += dark % 3 == 1
        return res