from collections import Counter
from typing import List

class Solution:
    def uncommonFromSentences(self, s1: str, s2: str) -> List[str]:
        freq = Counter((s1 + " " + s2).split())

        return [word for word, count in freq.items() if count == 1]