class Solution:
    def fourSum(self, nums: list[int], target: int) -> list[list[int]]:
        n = len(nums)
        result = set()

        for i in range(n):
            for j in range(i+1, n):
                my_set = set()

                for k in range(j+1, n):
                    required = target - (nums[i] + nums[j] + nums[k])

                    if required in my_set:
                        temp = [nums[i], nums[j], nums[k], required]
                        temp.sort()
                        result.add(tuple(temp))
                    my_set.add(nums[k])
        return [list(ans) for ans in result]