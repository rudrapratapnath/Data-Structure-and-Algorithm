s = "tree"

class Solution:
    def frequencySort(self, s: str) -> str:
        freq = {}
        res = []
        
        for i in s:
            if i in freq:
                freq[i] += 1
            else:
                freq[i] = 1

        

t = Solution()
print(t.frequencySort(s))