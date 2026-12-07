class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        n = len(hamsters)
        buckets = 0
        arr = list(hamsters)

        for i in range(n):

            if arr[i] != 'H':
                continue

            # Bucket already on left
            if i > 0 and arr[i - 1] == 'B':
                continue

            # Place bucket on right
            if i + 1 < n and arr[i + 1] == '.':
                arr[i + 1] = 'B'
                buckets += 1

            # Place bucket on left
            elif i > 0 and arr[i - 1] == '.':
                arr[i - 1] = 'B'
                buckets += 1

            else:
                return -1

        return buckets