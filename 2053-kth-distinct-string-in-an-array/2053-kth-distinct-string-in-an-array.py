class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n=len(arr)
        hmap={}
        for s in arr:
            hmap[s]=hmap.get(s,0)+1
        rem=k
        for key,val in hmap.items():
            if val==1:
                rem-=1
            if rem==0:
                return key
        return ""

        