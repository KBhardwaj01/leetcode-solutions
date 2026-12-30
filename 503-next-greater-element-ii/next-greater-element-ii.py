class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack=[]
        n=len(nums)
        ans=[-1]*n
        
        for i in range(2*n):
            idx=i%n
            while stack and nums[idx]>nums[stack[-1]]:
                prev=stack.pop()
                ans[prev]=nums[idx]
            if i<n:    
                stack.append(i)
        
        return ans