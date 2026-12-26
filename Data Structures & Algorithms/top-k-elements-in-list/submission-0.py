class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for s in nums:
            d[s]=d.get(s,0)+1

        vals=sorted(d,key=d.get,reverse=True)

        return vals[:k]