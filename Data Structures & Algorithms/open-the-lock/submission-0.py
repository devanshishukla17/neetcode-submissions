class Solution:
    def openLock(self, deadends: List[str], target: str) -> int:
        if target=="0000":
            return 0
        vis=set(deadends)
        if "0000" in vis:
            return -1
        begin={"0000"}
        end={target}
        s=0
        while begin and end:
            if len(begin)>len(end):
                begin,end=end,begin
            s+=1
            temp=set()
            for lock in begin:
                for i in range(4):
                    for j in [-1,1]:
                        digit=str((int(lock[i])+j+10)%10)
                        nlock=lock[:i]+digit+lock[i+1:]
                        if nlock in end:
                            return s
                        if nlock in vis:
                            continue
                        vis.add(nlock)
                        temp.add(nlock)
            begin=temp
        return -1