class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        m=len(triangle)
        dp=triangle[0].copy()
        for i in range(1,m):
            n=len(triangle[i])
            curr=[-1]*n
            up=float("inf")
            upleft=float("inf")
            for j in range(n):
                if j<len(dp):
                    up=dp[j]
                if j-1>=0:
                    upleft=dp[j-1]
                curr[j]=triangle[i][j]+min(up,upleft)
            dp=curr
        return min(dp)
                
        