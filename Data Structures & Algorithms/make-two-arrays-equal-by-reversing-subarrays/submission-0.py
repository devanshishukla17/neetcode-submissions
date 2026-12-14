class Solution:
    def canBeEqual(self, target: List[int], arr: List[int]) -> bool:
        cnt=[0]*1001
        for t in target:
            cnt[t]+=1
        for t in arr:
            if cnt[t]==0:
                return False
            cnt[t]-=1
        return True