
class Solution:
    def longestArithmetic(self, nums: list[int]) -> int:
        n = len(nums)

        diff = [0] * n

        for i in range(1, n):
            diff[i] = nums[i] - nums[i - 1]

        left = [2] * n
        right = [2] * n

        left[0] = 1
        right[n - 1] = 1

        # Longest arithmetic subarray ending at i
        for i in range(2, n):
            if diff[i] == diff[i - 1]:
                left[i] = left[i - 1] + 1

        # Longest arithmetic subarray starting at i
        for i in range(n - 3, -1, -1):
            if diff[i + 1] == diff[i + 2]:
                right[i] = right[i + 1] + 1

        ans = 3

        for i in range(n):
            ans = max(ans, left[i], right[i])

            # Extend from left
            if i > 0:
                ans = max(ans, left[i - 1] + 1)

            # Extend from right
            if i + 1 < n:
                ans = max(ans, right[i + 1] + 1)

            # Connect left and right
            if 0 < i < n - 1:
                d = nums[i + 1] - nums[i - 1]

                if d % 2 == 0:
                    d //= 2
                    length = 3

                    if i > 1 and d == diff[i - 1]:
                        length += left[i - 1] - 1

                    if i < n - 2 and d == diff[i + 2]:
                        length += right[i + 1] - 1

                    ans = max(ans, length)

        return ans
