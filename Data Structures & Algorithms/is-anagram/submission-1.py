class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        def getCounts(word):
            d = {}

            for c in word:
                if c not in d:
                    d[c] = 0
                d[c] += 1

            return d

        return getCounts(s) == getCounts(t)
        