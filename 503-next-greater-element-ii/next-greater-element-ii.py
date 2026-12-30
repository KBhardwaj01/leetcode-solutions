class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack=[]
        n=len(nums)
        ans=[-1]*n
        
        for i in range(n):
            while stack and nums[i]>nums[stack[-1]]:
                idx=stack.pop()
                ans[idx]=nums[i]
            stack.append(i)
        while stack:
            for i in range(n):
                while stack and nums[i]>nums[stack[-1]]:
                    idx=stack.pop()
                    ans[idx]=nums[i]
            stack.pop()
        return ans