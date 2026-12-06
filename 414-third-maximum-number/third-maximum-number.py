class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        largest = float("-inf")
        s_largest = float("-inf")
        t_largest = float("-inf")

        for i in range(len(nums)):
            if nums[i] == largest or nums[i] == s_largest or nums[i] == t_largest:
                continue

            if nums[i] > largest:
                t_largest = s_largest
                s_largest = largest
                largest = nums[i]

            elif nums[i] > s_largest:
                t_largest = s_largest
                s_largest = nums[i]

            elif nums[i] > t_largest:
                t_largest = nums[i]

        if t_largest == float("-inf"):
            return largest

        return t_largest