class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        numset = set(nums)
        vals = []

        while len(numset) > 0:
            val = numset.pop()
            i1 = 1
            i2 = 1
            j = 1

            while val+i1 in numset:
                numset.discard(val+i1)
                i1 += 1
                j += 1

            while val-i2 in numset:
                numset.discard(val-i2)
                i2 += 1
                j += 1

            vals.append(j)

        return max(vals) if vals else 0