class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:

        n = len(nums)
        res = [-1]*n
        stack = []

        for i in range(2*n):

            idx = i % n

            while len(stack) > 0 and nums[stack[-1]] < nums[idx]:

                prev = stack.pop()
                res[prev] = nums[idx] 

            if i < n:
                stack.append(idx)

        return res            
        