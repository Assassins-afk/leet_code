import heapq
from sortedcontainers import SortedList

class Solution:
    def busiestServers(self, k: int, arrival: list[int], load: list[int]) -> list[int]:
        available = SortedList(range(k))
        busy = []
        count = [0] * k

        for i, (t, l) in enumerate(zip(arrival, load)):
            while busy and busy[0][0] <= t:
                _, sid = heapq.heappop(busy)
                available.add(sid)

            if not available:
                continue 

            target = i % k
            pos = available.bisect_left(target)

            if pos == len(available):
                sid = available[0]
            else:
                sid = available[pos]

            available.remove(sid)
            count[sid] += 1
            heapq.heappush(busy, (t + l, sid))

        best = max(count)
        return [i for i, c in enumerate(count) if c == best]