class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        ans=""
        for i, x in enumerate(strs[0]):
            for j in range(1,len(strs)):
                if i==len(strs[j]) or strs[j][i]!=x:
                    return ans
            ans=ans+x
        return ans