class Solution:
    def sortJumbled(self, mapping: List[int], nums: List[int]) -> List[int]:
        def getMapped(num):
            if num == 0:
                return mapping[0]

            result = 0
            place = 1

            while num > 0:
                digit = num % 10
                result += mapping[digit] * place
                place *= 10
                num //= 10

            return result

        return sorted(nums, key=getMapped)