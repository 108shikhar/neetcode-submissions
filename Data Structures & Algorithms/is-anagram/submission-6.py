class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        a,b={},{}
        for i, x in enumerate(s):
            if x not in a:
                a[x]=1
            else:
                a[x]=a[x]+1
        for j, y in enumerate(t):
            if y not in b:
                b[y]=1
            else:
                b[y]=b[y]+1
        if a==b:
            return True
        elif a!=b:
            return False