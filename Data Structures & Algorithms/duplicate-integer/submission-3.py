class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        unique=set(nums)
        if len(unique)==len(nums):
            return False
        elif len(unique)!=len(nums):
            return True
        """
        d={}
        for i in range(len(nums)):
            if nums[i] not in d:
                d[nums[i]]=1
            elif nums[i] in d:
                d[nums[i]]=d[nums[i]]+1
        for key, value in d.items():
            if value>1:
                return True
        return False
        """