class Solution:
    def appealSum(self, s: str) -> int:
        n = len(s)
        last = [-1] * 26
        ans = 0

        for i, c in enumerate(s):
            idx = ord(c) - ord('a')

            ans += (i - last[idx]) * (n - i)

            last[idx] = i

        return ans
