class Solution:
    def thirdMax(self, nums: list[int]) -> int:
        largest = float("-inf")
        s_largest = float("-inf")
        t_largest = float("-inf")

        for num in nums:
            if num == largest or num == s_largest or num == t_largest:
                continue

            if num > largest:
                t_largest = s_largest
                s_largest = largest
                largest = num

            elif num > s_largest:
                t_largest = s_largest
                s_largest = num

            elif num > t_largest:
                t_largest = num

        if t_largest == float("-inf"):
            return largest

        return t_largest