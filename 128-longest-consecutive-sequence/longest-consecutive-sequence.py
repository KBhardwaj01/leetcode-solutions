class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        myset=set()
        longest=0
        for num in nums:
            myset.add(num)
        for n in myset:
            if n-1 not in myset:
                length=1
                
                while n+1 in myset:
                    n=n+1
                    length+=1

                longest=max(length,longest)

        return longest
