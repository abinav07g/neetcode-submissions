class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        import math
        pdt=math.prod(nums)
        fin=[0]*len(nums)
        for i in range(len(nums)):
            if nums[i]==0:
                fin[i]=math.prod(nums[:i]+nums[i+1:])
            else:
                fin[i]=pdt//nums[i]
        return fin
        