class Solution:
    def longestDiverseString(self, a: int, b: int, c: int) -> str:
        def rec(max1,max2,max3,char1,char2,char3):
            if max1<max2:
                return rec(max2,max1,max3,char2,char1,char3)
            if max2<max3:
                return rec(max1,max3,max2,char1,char3,char2)
            if max2==0:
                return [char1]*min(2,max1)
            u1=min(2,max1)
            u2=1 if max1-u1>=max2 else 0
            ans=[char1]*u1 + [char2]*u2
            return ans+rec(max1-u1,max2-u2,max3,char1,char2,char3)
        return ''.join(rec(a,b,c,'a','b','c'))