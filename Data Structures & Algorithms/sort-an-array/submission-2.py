class Solution:
    def sortArray(self, nums: List[int]) -> List[int]:
        def sorting(nums):
            if len(nums)<=1:
                return nums
            m=len(nums)//2
            a=nums[:m]
            b=nums[m:]
            a=sorting(a)
            b=sorting(b)
            p,q=len(a),len(b)
            i,j=0,0
            ans=[]
            while i<p and j<q:
                if a[i]<=b[j]:
                    ans.append(a[i])
                    i=i+1
                elif a[i]>b[j]:
                    ans.append(b[j])
                    j=j+1
            while i<p:
                ans.append(a[i])
                i=i+1
            while j<q:
                ans.append(b[j])
                j=j+1
            return ans           
        return sorting(nums)