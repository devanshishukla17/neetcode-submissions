class Solution:
    def maximumOddBinaryNumber(self, s: str) -> str:
        n=len(s)
        s=[c for c in s]
        l=0
        for i in range(n):
            if s[i]=="1":
                s[i],s[l]=s[l],s[i]
                l+=1
        s[l-1],s[n-1]=s[n-1],s[l-1]
        return "".join(s)