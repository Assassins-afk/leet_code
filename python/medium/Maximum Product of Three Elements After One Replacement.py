from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        nums.sort()
        n = len(nums)
        limit = 100000
        
        ans = -float('inf')
        
        if n >= 4:
            ans = max(ans, nums[0] * nums[1] * nums[-1])
            ans = max(ans, nums[-1] * nums[-2] * nums[-3])
            
        top = sorted([(v, i) for i, v in enumerate(nums)], reverse=True)[:5]
        bot = sorted([(v, i) for i, v in enumerate(nums)])[:5]
        
        for i in range(n):
            pool = []
            seen = set()
            for v, j in top + bot:
                if j != i and j not in seen:
                    seen.add(j)
                    pool.append(v)
                    
            max_p = -float('inf')
            min_p = float('inf')
            
            m = len(pool)
            for a in range(m):
                for b in range(a + 1, m):
                    p = pool[a] * pool[b]
                    if p > max_p: max_p = p
                    if p < min_p: min_p = p
                    
            if max_p != -float('inf'):
                ans = max(ans, max_p * limit)
                ans = max(ans, max_p * (-limit))
                ans = max(ans, min_p * limit)
                ans = max(ans, min_p * (-limit))
                
        return ans