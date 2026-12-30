n = [4,1,2,1,2]

class Solution:
    def singleNumber(self, n: list[int]) -> int:
        freq = {}

        for i in n:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        e = 0
        for key, value in freq.items():
            if value == 1:
                e = key
            else:
                continue

        return e

s = Solution()
print(s.singleNumber(n))