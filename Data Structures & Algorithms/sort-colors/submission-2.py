class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #insertion-sort
        for i in range(1,len(nums)):
            x=nums[i]
            j=i-1
            while j>=0 and x<nums[j]:
                nums[j+1],nums[j]=nums[j],nums[j+1]
                j=j-1
            nums[j+1]=x