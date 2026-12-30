class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n = len(arr)

        for i in range(n):
            count = 0

            for j in range(n):
                if arr[i] == arr[j]:
                    count += 1
            
            if count == 1:
                k -= 1

            if k == 0:
                return arr[i]

        return ""