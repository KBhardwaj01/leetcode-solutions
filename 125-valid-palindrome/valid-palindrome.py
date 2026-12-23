class Solution:
    def isPalindrome(self, s: str) -> bool:
#we take 2 pointers, one at start and one at end of string , keep checking if value at pointers is alphanumeric or not , if not move that pointer and skip that value. when value at both pointers are alphanumeric , then compare both values, if they are equal them move forward both pointers and if not return - not valid palindrome and end#
    
        left=0
        right=len(s)-1
        s=s.lower()
        while left<right:
            
            if not s[left].isalnum():
                left += 1
                continue

            if not s[right].isalnum():
                right -= 1
                continue


            if (s[left].isalnum() and s[right].isalnum()):
                if s[left]!=s[right]:
                    return False
                
                else:
                    left+=1
                    right-=1
        return True


