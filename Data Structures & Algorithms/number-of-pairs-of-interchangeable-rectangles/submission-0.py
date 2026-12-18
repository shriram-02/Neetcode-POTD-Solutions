from typing import List
from math import gcd

class Solution:
    def interchangeableRectangles(self, rectangles: List[List[int]]) -> int:

        mp = {}
        ans = 0

        for w, h in rectangles:

            g = gcd(w, h)

            ratio = (w // g, h // g)

            ans += mp.get(ratio, 0)

            mp[ratio] = mp.get(ratio, 0) + 1

        return ans