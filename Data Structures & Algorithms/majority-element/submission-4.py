class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        val,d=len(nums)//2,{}
        for i, x in enumerate(nums):
            if x not in d:
                d[x]=1
            else:
                d[x]=d[x]+1
        for key, values in d.items():
            if values>val:
                return key