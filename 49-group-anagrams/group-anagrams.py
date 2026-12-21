from collections import Counter
class Solution:
    
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        mp={}
        result=[]
        for s in strs:
            if tuple(sorted(s)) in mp.keys():
                mp[tuple(sorted(s))].append(s)
            else: 
                mp[tuple(sorted(s))]=[s]
        
        for m in mp:
            result.append(mp[m])

        return result
        

