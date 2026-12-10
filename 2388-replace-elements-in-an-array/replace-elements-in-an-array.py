class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:

        pos = {}

        for i in range(len(nums)):
            pos[nums[i]] = i

        for old, new in operations:
            i = pos[old]

            nums[i] = new

            pos[new] = i
            del pos[old]

        return nums