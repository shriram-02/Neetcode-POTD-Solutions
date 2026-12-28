class Solution:
    def checkAlmostEquivalent(self, word1: str, word2: str) -> bool:
        for ch in "abcdefghijklmnopqrstuvwxyz":
            if abs(word1.count(ch) - word2.count(ch)) > 3:
                return False
        return True