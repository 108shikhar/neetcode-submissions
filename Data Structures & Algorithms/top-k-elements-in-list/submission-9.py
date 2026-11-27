class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        d={}
        for i, x in enumerate(nums):
            if x not in d:
                d[x]=1
            elif x in d:
                d[x]=d[x]+1
        res=sorted(d.items(), key=lambda x: x[1], reverse=True)
        ans=[]
        for key, value in res:
            ans.append(key)
            if len(ans)==k:
                return ans