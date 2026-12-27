from functools import cmp_to_key
from typing import List

class Solution:
    def largestNumber(self, nums: List[int]) -> str:
        def compare(a, b):
            if a + b > b + a:
                return -1
            elif a + b < b + a:
                return 1
            return 0

        arr = list(map(str, nums))
        arr.sort(key=cmp_to_key(compare))

        return "0" if arr[0] == "0" else "".join(arr)