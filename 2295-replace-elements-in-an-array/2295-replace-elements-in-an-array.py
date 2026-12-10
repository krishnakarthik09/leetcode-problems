class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        seen={}
        for i in range(len(nums)):
            seen[nums[i]]=i
        for j in range(len(operations)):
            if operations[j][0] in seen:
                ind=seen[operations[j][0]]
                nums[ind]=operations[j][1]
                del seen[operations[j][0]]
                seen[operations[j][1]]=ind
        return nums
       
