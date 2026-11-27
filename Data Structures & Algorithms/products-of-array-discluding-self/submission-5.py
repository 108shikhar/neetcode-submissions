class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        pre,post=1,1
        prefix=[]
        suffix=[]
        for i in range(0,len(nums)):
            prefix.append(pre)
            pre=pre*nums[i]
        j=len(nums)-1
        while j>=0:
            suffix.append(post)
            post=post*nums[j]
            j=j-1
        suffix.reverse()
        ans=[]
        for i in range(len(nums)):
            ans.append(prefix[i]*suffix[i])
        return ans
        