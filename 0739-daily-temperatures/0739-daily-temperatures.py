class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:

        n = len(temperatures)
        res = [0]*n
        stack =[]

        for i in range(n):

            while len(stack) != 0 and temperatures[i] > temperatures[stack[-1]]:

                prev = stack.pop()
                days = i - prev
                res[prev] = days

            stack.append(i)

        return res        
        