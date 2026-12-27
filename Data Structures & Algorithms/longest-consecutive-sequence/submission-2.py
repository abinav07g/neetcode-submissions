class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        vals = []

        if len(nums) == 0:
            return 0

        while len(numset) > 0:
            minval = min(numset)
            i = 0
            j = 0

            while minval+i in numset:
                numset.discard(minval+i)
                j += 1
                i += 1

            vals.append(j)

        return max(vals)