class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d={}
        for i in range(len(strs)):
            x=strs[i]
            y="".join(sorted(x))
            if y not in d:
                d[y]=[]
                d[y].append(x)
            else:
                d[y].append(x)
        ans=[]
        for key, values in d.items():
            ans.append(values)
        return ans