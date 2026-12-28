class Solution:
    def firstMissingPositive(self, nums: List[int]) -> int:
        nums.append(0)
        nums=set(nums)
        val=2**31
        for i in nums:
            if i+1 not in nums and i+1>0:
                val=min(val,i+1)
            if i-1 not in nums and i-1>0:
                val=min(val,i-1)
        return val

        