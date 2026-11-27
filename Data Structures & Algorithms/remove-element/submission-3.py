class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        ans=[]
        for i, x in enumerate(nums):
            if x!=val:
                ans.append(x)
        k=len(ans)
        nums[:]=ans
        return k