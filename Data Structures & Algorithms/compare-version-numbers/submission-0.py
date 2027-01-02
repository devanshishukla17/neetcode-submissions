class Solution:
    def compareVersion(self, version1: str, version2: str) -> int:
        ver1=[int(v) for v in version1.split(".")]
        ver2=[int(v) for v in version2.split(".")]
        n1,n2=len(ver1),len(ver2)
        for i in range(max(n1,n2)):
            v1=ver1[i] if i<n1 else 0
            v2=ver2[i] if i<n2 else 0
            if v1>v2:
                return 1
            elif v1<v2:
                return -1
        return 0