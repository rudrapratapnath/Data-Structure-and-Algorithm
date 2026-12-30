n = [1, 2, 1, 2, 1, 2, 3, 1, 3, 2]
k = 2

class Solution:
    def topKFrequent(self, n: list[int], k: int) -> list[int]:
        freq = {}
        res = []
        c = 0

        for i in n:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        for key, value in freq.items():
            if value > 1:
                res.append(key)
                c += 1
            if c == k:
                break

        return res

s = Solution()
print(s.topKFrequent(n, k))