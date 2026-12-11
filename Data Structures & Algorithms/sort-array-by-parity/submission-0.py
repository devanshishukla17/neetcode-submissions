class Solution:
    def sortArrayByParity(self, nums: List[int]) -> List[int]:
        l,n=0,len(nums)
        for r in range(n):
            if nums[r]%2==0:
                nums[l],nums[r]=nums[r],nums[l]
                l+=1
        return nums