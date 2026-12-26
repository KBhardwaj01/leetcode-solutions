class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        #calculate sum of first k elements:first window upto index k-1
        window_sum = sum(nums[:k])
        max_sum = window_sum

        #start from k index
        for i in range(k, len(nums)):
            window_sum += nums[i] - nums[i - k]
            #Instead of re-adding all k elements from scratch, this updates the sum in \(O(1)\) time by adding the new element entering on the right (nums[i]) and subtracting the oldest element dropping off the left (nums[i - k]).

            if window_sum > max_sum:
                max_sum = window_sum

        return max_sum / k
