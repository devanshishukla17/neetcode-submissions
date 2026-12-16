class Solution:
    def areAlmostEqual(self, s1: str, s2: str) -> bool:
        m,n=len(s1),len(s2)
        f=s=-1
        for i in range(m):
            if s1[i]!=s2[i]:
                if f==-1:
                    f=i
                elif s==-1:
                    s=i
                else:
                    return False
        if f==-1:
            return True
        if s==-1:
            return False
        return s1[f]==s2[s] and s1[s]==s2[f]