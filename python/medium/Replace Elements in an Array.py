class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        indices = {}
        for i, val in enumerate(nums):
            indices[val] = i

        for prev, next in operations:
            i = indices[prev]
            nums[i] = next
            del indices[prev]
            indices[next] = i

        return nums