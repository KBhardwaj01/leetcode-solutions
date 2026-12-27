class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        l=0
        cursum=0
        minwin=float("inf")
        for r in range(len(nums)):
            cursum+=nums[r]
            while cursum>=target:
                minwin=min(minwin,r-l+1)

                cursum-=nums[l]
                l+=1
        return 0 if minwin == float("inf") else minwin