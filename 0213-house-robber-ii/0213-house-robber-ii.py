class Solution:
    def rob(self, nums: list[int]) -> int:
        n=len(nums)
        if n==1:
            return nums[0]
        prev=nums[0]
        prev2=0
        Aprev=nums[1]
        Aprev2=0
        for i in range(1,n):
            if i<n-1:
                pick=nums[i]
                if i-2>=0:
                    pick+=prev2
                notpick=prev
                cur1=max(pick,notpick)
                prev2=prev
                prev=cur1
            if i>1:
                pick=nums[i]
                if i-2>=0:
                    pick+=Aprev2
                notpick=Aprev
                cur2=max(pick,notpick)
                Aprev2=Aprev
                Aprev=cur2
        return max(prev,Aprev)




        
        