class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        count={}
        l,r=0,0
        maxf=0
        res=0
        for r in range(len(s)):
            count[s[r]]=count.get(s[r],0)+1
            maxf=max(maxf,count[s[r]])
            #(r - l + 1) - maxf is the number of characters in the window that are not the most frequent character—i.e., how many replacements you'd need.If that exceeds k, the window has too many replacements to make uniform.
            while (r-l+1)-maxf>k:
                count[s[l]]-=1
                l+=1
            res=max(res,r-l+1)
            #Once the window is valid again, updates res with the larger of the previous best or the current window length.
        return res