class Solution:
    

    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        m=len(matrix)
        n=len(matrix[0])
        dp=matrix[0].copy()
        for i in range(1,m):
            curri=[-1]*n
            upleft=float("inf")
            upright=float("inf")
            up=float("inf")
            for j in range(n):
                up=dp[j]
                if j-1>=0:
                    upleft=dp[j-1]
                if j+1<n:
                    upright=dp[j+1]
                curri[j]=matrix[i][j]+min(up,upleft,upright)

            dp=curri
        return min(dp)

        