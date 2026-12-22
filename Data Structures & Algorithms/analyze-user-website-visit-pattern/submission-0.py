from collections import defaultdict
from itertools import combinations

class Solution:
    def mostVisitedPattern(self, username: List[str], timestamp: List[int], website: List[str]) -> List[str]:
        users = defaultdict(list)

        for u, t, w in zip(username, timestamp, website):
            users[u].append((t, w))

        count = defaultdict(int)

        for u in users:
            sites = [w for t, w in sorted(users[u])]
            patterns = set(combinations(sites, 3))

            for p in patterns:
                count[p] += 1

        return list(min(count, key=lambda x: (-count[x], x)))