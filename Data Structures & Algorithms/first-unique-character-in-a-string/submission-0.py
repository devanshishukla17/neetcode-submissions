class Solution:
    def firstUniqChar(self, s: str) -> int:
        ans=n=len(s)
        for ch in range(ord('a'),ord('z')+1):
            ind=s.find(chr(ch))
            if ind!=-1 and s.rfind(chr(ch))==ind:
                ans=min(ans,ind)
        return -1 if ans==n else ans