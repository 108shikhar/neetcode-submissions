class Solution:
    def majorityElement(self, nums: List[int]) -> List[int]:
        d,n={},len(nums)//3
        for i, x in enumerate(nums):
            if x not in d:
                d[x]=1
            elif x in d:
                d[x]=d[x]+1
        ans=[]
        d=sorted(d.items(), key=lambda x: x[1], reverse=True)
        for key, value in d:
            if value>n:
                ans.append(key)
        return ans