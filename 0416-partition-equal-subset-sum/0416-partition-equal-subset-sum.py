class Solution:
    def isSubsetSum(self, arr: list[int], sum: int) -> bool:
        # code here
        n=len(arr)
        dp=[False]*(sum+1)
        dp[0]=True
        if arr[0]<=sum:
            dp[arr[0]]=True
        for ind in range(1,n):
            curr=[0]*(sum+1)
            curr[0]=True
            for target in range(1,sum+1):
                take=False
                if arr[ind]<=target:
                    take=dp[target-arr[ind]]
                nottake=dp[target]
                curr[target]=take or nottake
            dp=curr
        return dp[sum]
    def canPartition(self, nums: list[int]) -> bool:
        n=len(nums)
        total=sum(nums)
        if total%2==1:
            return False
        return self.isSubsetSum(nums,total//2)
        # target=total//2
        # dp=[[False]*(target+1) for _ in range(n)]
        # for i in range(n):
        #     dp[i][0]=True
        # if nums[0]<=target:
        #     dp[0][nums[0]]=True
        # for ind in range(1,n):
        #     for j in range(1,target+1):
        #         take=False
        #         if nums[ind]<=j:
        #             take=dp[ind-1][j-nums[ind]]
        #         nottake=dp[ind-1][j]
        #         dp[ind][j]=take or nottake
        # return dp[n-1][target]

        