class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
        m=len(obstacleGrid)
        n=len(obstacleGrid[0])
        if obstacleGrid[0][0]==1 or obstacleGrid[m-1][n-1]==1:
            return 0

        dp=[0]*n
        for i in range(m):
            curr=[0]*n
            for j in range(n):
                if i==0 and j==0:
                    curr[j]=1
                elif obstacleGrid[i][j]==1:
                    continue
                else:
                    if i>0:
                        curr[j]+=dp[j]
                    if j>0:
                        curr[j]+=curr[j-1]
            dp=curr
        return dp[n-1]

        