class Solution:
    def removeDuplicates(self, s: str) -> str:

        stk = []

        for i in range(len(s)):

            if len(stk)==0:
                stk.append(s[i])
                i+=1
            elif stk[-1]!=s[i]:
                stk.append(s[i])
                i+=1
            else:
                stk.pop()
                i+=1

        return ''.join(stk)             
        