class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        n, m = len(s), len(t)

        # pref[k]: minimum end-bound (exclusive) in t to match s[:k]
        pref = [m + 1] * (n + 1)
        pref[0] = 0
        j = 0
        for i in range(n):
            while j < m and t[j] != s[i]:
                j += 1
            if j < m:
                j += 1
                pref[i + 1] = j
            else:
                break

        # Already a valid subsequence without any replacement
        if pref[n] <= m:
            return True

        # suff[k]: earliest start index in t to match s[k:]
        suff = [-1] * (n + 1)
        suff[n] = m
        j = m - 1
        for i in range(n - 1, -1, -1):
            while j >= 0 and t[j] != s[i]:
                j -= 1
            if j >= 0:
                suff[i] = j
                j -= 1
            else:
                break

        # Try replacing s[i] and require at least one unused char in t between matches
        for i in range(n):
            if pref[i] <= m and suff[i + 1] != -1 and pref[i] < suff[i + 1]:
                return True

        return False