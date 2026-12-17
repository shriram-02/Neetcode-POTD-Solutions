class Solution:
    def sequentialDigits(self, low: int, high: int) -> List[int]:
        res = []

        for length in range(len(str(low)), len(str(high)) + 1):
            for start in range(1, 11 - length):
                num = int("".join(str(i) for i in range(start, start + length)))

                if low <= num <= high:
                    res.append(num)

        return res