class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        val=set(nums)
        longest=0
        for n in nums:
            if n-1 not in val:
                length=0
                while n+length in val:
                    length=length+1
                longest=max(length,longest)
        return longest