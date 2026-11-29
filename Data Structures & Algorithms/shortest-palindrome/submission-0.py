class Solution:
    def shortestPalindrome(self, s: str) -> str:
        n=len(s)
        a=s[::-1]
        for i in range(n):
            if s[:n-i] == a[i:]:
                return a[:i]+s
        return ""