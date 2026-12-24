class Solution:
    def countSquares(self, matrix: list[list[int]]) -> int:
        m=len(matrix)
        n=len(matrix[0])
        dp=[[-1]*n for _ in range(m)]
        dp[0]=matrix[0].copy()
        for i in range(1,m):
            dp[i][0]=matrix[i][0]
        for i in range(1,m):
            for j in range(1,n):
                if matrix[i][j]==0:
                    dp[i][j]=0
                else:
                    dp[i][j]=1+min(dp[i-1][j],dp[i-1][j-1],dp[i][j-1])
        summ=0
        for i in range(m):
            for j in range(n):
                summ+=dp[i][j]
        return summ

      
        