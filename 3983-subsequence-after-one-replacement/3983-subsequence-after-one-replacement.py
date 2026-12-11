class Solution:
    def canMakeSubsequence(self, s: str, t: str) -> bool:
        m = len(s)
        n=len(t)
        if m>n:
            return False
        without_change = 0
        with_change = 0

        for ch in t:

            # Normal matching with at most one replacement
            if with_change < m and s[with_change] == ch:
                with_change += 1

            # Consider using the replacement now
            with_change = max(with_change, without_change + 1)

            # Normal matching without replacement
            if without_change < m and s[without_change] == ch:
                without_change += 1

            if with_change == m:
                return True

        return False