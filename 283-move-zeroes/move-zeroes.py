class Solution:
    def moveZeroes(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        #Fast and slow pointer
        #fast pointer keeps moving and slow finds position where the next zero should go
        #both start at zero , whenever fast finds a non zero , replace it with slow
#Golden Rule for Slow/Fast Two Pointers

#Slow moves only after placing a valid element.
#fast
#	Visit every element exactly once.
#slow
#	Mark the next position where a non-zero should be written.
        l=0
    

        for r in range(len(nums)):
            if nums[r]!=0:
                nums[r],nums[l]=nums[l],nums[r]
                l+=1
            
            




   