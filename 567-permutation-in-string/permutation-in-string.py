class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        n1, n2 = len(s1), len(s2)
        if n1 > n2:
            return False

        count1 = [0] * 26
        count2 = [0] * 26

        for i in range(n1):
            count1[ord(s1[i]) - ord('a')] += 1
            #Converts character s1[i] to an index 0..25 using ASCII code points (ord('a') is 97, so 'a' -> 0, 'b' -> 1, ..., 'z' -> 25) and increments its count.
            count2[ord(s2[i]) - ord('a')] += 1

        if count1 == count2:
            return True
            #Checks if the very first window s2[0:n1] is already a permutation of s1. In Python, list equality compares all 26 elements.

        for i in range(n1, n2):
            count2[ord(s2[i]) - ord('a')] += 1
            count2[ord(s2[i - n1]) - ord('a')] -= 1
            if count1 == count2:
                return True
                #After shifting by one character, checks if the new window matches s1's counts. If so, we found a valid permutation substring.

        return False

