class Solution:
    def applyOperations(self, nums: List[int]) -> List[int]:
        n,l=len(nums),0
        for i in range(n):
            if i<n-1 and nums[i]==nums[i+1] and nums[i]!=0:
                nums[i]*=2
                nums[i+1]=0
            if nums[i]!=0:
                nums[i],nums[l]=nums[l],nums[i]
                l+=1
        return nums