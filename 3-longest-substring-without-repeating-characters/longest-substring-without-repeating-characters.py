class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        seen=set()
        l=0
        count=0
        maxcount=0
        for r in range(len(s)):
            while s[r] in seen:
                #while it is in seen keep removing elements from left, we will be left with Longest Substring Without Repeating Characters
                count+=1
                seen.remove(s[l])
                l+=1
            seen.add(s[r])
            #calculate maxcount for every position of r 
            maxcount=max(maxcount,r-l+1)

            
        return maxcount
        
            
            
