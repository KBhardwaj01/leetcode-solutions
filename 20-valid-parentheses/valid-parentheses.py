class Solution:
    def isValid(self, s: str) -> bool:
        stack=[]
        #Maintain a dictionary mapping closing brackets to opening brackets
        mapp={'}':'{',']':'[',')':'('}
        for char in s:
            if char in mapp:
                if not stack or stack[-1]!=mapp[char]:
                    return False
                stack.pop()
            else:
                stack.append(char)
        return not stack
