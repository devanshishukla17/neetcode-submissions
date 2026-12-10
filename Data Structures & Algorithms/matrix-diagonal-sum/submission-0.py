class Solution:
    def diagonalSum(self, mat: List[List[int]]) -> int:
        ans,n=0,len(mat)
        for r in range(n):
            ans+=mat[r][r]
            ans+=mat[r][n-r-1]
        return ans-(mat[n//2][n//2] if n&1 else 0)