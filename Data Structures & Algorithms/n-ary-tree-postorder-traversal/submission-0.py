"""
# Definition for a Node.
class Node:
    def __init__(self, val: Optional[int] = None, children: Optional[List['Node']] = None):
        self.val = val
        self.children = children
"""

class Solution:
    def postorder(self, root: 'Node') -> List[int]:
        ans=[]
        if not root:
            return ans
        st=[(root,False)]
        while st:
            node,visited=st.pop()
            if visited:
                ans.append(node.val)
            else:
                st.append((node,True))
                for c in reversed(node.children):
                    st.append((c,False))
        return ans