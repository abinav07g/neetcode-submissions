class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        pref=[0]*len(nums)
        suff=[0]*len(nums)

        pref[0]=suff[-1]=1

        for i in range(1,len(nums)):
            pref[i]=pref[i-1]*nums[i-1]
            suff[-(i+1)]=suff[-i]*nums[-i]

        finl=[0]*len(nums)

        for i in range(len(nums)):
            finl[i]=pref[i]*suff[i]

        return finl