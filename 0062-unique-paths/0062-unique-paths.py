class Solution:
    # def solve(self,row,col,m,n,dp):
    #     if row==m-1 and col==n-1:
    #         return 1
    #     if row>=m:
    #         return 0
    #     if col>=n:
    #         return 0
    #     if dp[row][col]!=-1:
    #         return dp[row][col]
    #     Right=self.solve(row+1,col,m,n,dp)
    #     Down=self.solve(row,col+1,m,n,dp)
    #     dp[row][col]=Right+Down
    #     return Right+Down
    def uniquePaths(self, m: int, n: int) -> int:
        dp=[0]*n
        for i in range(m):
            curr=[0]*n
            for j in range(n):
                if i==0 and j==0:
                    curr[0]=1
                else:
                    if j>0:
                        curr[j]+=curr[j-1]
                    curr[j]+=dp[j]
            dp=curr
        return dp[-1]
                   


       
        