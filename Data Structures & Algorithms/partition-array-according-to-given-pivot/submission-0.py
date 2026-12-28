class Solution:
    def pivotArray(self, nums: List[int], pivot: int) -> List[int]:
        n = len(nums)
        res = [pivot] * n
        l, r = 0, n - 1
        for i in range(n):
            j = n - 1 - i
            if nums[i] < pivot:
                res[l] = nums[i]
                l += 1
            if nums[j] > pivot:
                res[r] = nums[j]
                r -= 1
        return res