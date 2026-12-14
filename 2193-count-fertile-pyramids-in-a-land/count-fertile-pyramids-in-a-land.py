
class Solution:
    def countPyramids(self, grid):
        m, n = len(grid), len(grid[0])

        def count(grid):
            dp = [[0] * n for _ in range(m)]
            ans = 0

            for i in range(m - 1, -1, -1):
                for j in range(n):

                    if grid[i][j] == 0:
                        continue

                    left = dp[i + 1][j - 1] if i + 1 < m and j > 0 else 0
                    mid = dp[i + 1][j] if i + 1 < m else 0
                    right = dp[i + 1][j + 1] if i + 1 < m and j + 1 < n else 0

                    dp[i][j] = 1 + min(left, mid, right)

                    ans += dp[i][j] - 1

            return ans

        return count(grid) + count(grid[::-1])
