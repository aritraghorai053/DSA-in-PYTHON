
class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        if n > m:
            return False

        # Prefix: earliest ending position in t
        prefix = [0] * (n + 1)
        j = 0

        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1

            if j == m:
                prefix[i + 1] = m + 1
            else:
                j += 1
                prefix[i + 1] = j

        # Already a subsequence
        if prefix[n] <= m:
            return True

        # Suffix: latest starting position in t
        suffix = [m] * (n + 1)
        j = m - 1

        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1

            if j < 0:
                suffix[i] = -1
            else:
                suffix[i] = j
                j -= 1

        # Try replacing each character
        for i in range(n):
            if prefix[i] < suffix[i + 1]:
                return True

        return False
