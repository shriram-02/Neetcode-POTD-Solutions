class Solution:
    def leastBricks(self, wall: List[List[int]]) -> int:
        from collections import defaultdict

        gaps = defaultdict(int)

        for row in wall:
            pos = 0
            for brick in row[:-1]:
                pos += brick
                gaps[pos] += 1

        return len(wall) - max(gaps.values(), default=0)