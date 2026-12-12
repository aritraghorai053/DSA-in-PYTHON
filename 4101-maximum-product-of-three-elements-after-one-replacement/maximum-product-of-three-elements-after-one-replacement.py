class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        mx = 0
        mx2 = 0

        for num in nums:
            num = abs(num)

            if num > mx:
                mx2 = mx
                mx = num

            elif num > mx2:
                mx2 = num

        return mx * mx2 * 100000
