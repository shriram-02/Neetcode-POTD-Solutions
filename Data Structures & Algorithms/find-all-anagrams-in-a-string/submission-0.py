class Solution:
    def findAnagrams(self, s: str, p: str) -> List[int]:
        res = []
        k = len(p)

        if len(s) < k:
            return res

        p_count = [0] * 26
        s_count = [0] * 26

        for i in range(k):
            p_count[ord(p[i]) - ord('a')] += 1
            s_count[ord(s[i]) - ord('a')] += 1

        if p_count == s_count:
            res.append(0)

        for i in range(k, len(s)):
            s_count[ord(s[i]) - ord('a')] += 1
            s_count[ord(s[i-k]) - ord('a')] -= 1

            if s_count == p_count:
                res.append(i - k + 1)

        return res