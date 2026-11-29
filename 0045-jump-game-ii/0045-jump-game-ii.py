class Solution:
    def jump(self, nums: list[int]) -> int:
        n=len(nums)
        r=0
        l=0
        jumps=0
        while r<n-1:
            farthest=0
            for i in range(l,r+1):
                farthest=max(farthest,i+nums[i])
            l=r+1
            r=farthest
            jumps+=1
        return jumps
        
        