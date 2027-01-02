class Solution:
    def lastStoneWeightII(self, stones: list[int]) -> int:
        n=len(stones)
        total=sum(stones)
        prev=[False]*((total//2)+1)
        prev[0]=True
        if stones[0]<=(total//2):
            prev[stones[0]]=True
        # for i in range(n):
        #     dp[i][0]=True
        for i in range(1,n):
            curr=[False]*((total//2)+1)
            curr[0]=True
            for j in range(1,(total//2)+1):
                nottake=prev[j]
                take=False
                if stones[i]<=j:
                    take=prev[j-stones[i]]
                curr[j]=nottake or take
            prev=curr
        mini=float("inf")
        for j in range((total//2)+1):
            if prev[j]:
                s1=j
                s2=total-j
                mini=min(mini,abs(s1-s2))
        return mini


        
        