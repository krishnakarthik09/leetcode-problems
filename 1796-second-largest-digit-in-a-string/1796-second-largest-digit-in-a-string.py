class Solution:
    def secondHighest(self, s: str) -> int:
        n=len(s)
        fl=-1
        sl=-1
        for i in range(n):
            if not s[i].isalpha():
                if fl<int(s[i]):
                    sl=fl
                    fl=int(s[i])
                elif int(s[i])!=fl:
                    d=int(s[i])
                    sl=max(sl,d)
        return sl
        