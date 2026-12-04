class Solution:
    def removeDuplicates(self, s: str) -> str:
        
        stk = []

        for ch in s:

            if not stk:
                stk.append(ch)
            elif stk[-1] != ch:
                stk.append(ch)
            else:
                stk.pop()

        return ''.join(stk)                