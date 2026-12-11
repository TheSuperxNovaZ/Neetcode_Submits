class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        ls1 = len(s1)
        ls2 = len(s2)
        if ls2<ls1:
            return False
        freq1 = [0]*26
        freq2 = [0]*26
        for char in s1:
            freq1[ord(char)-ord('a')]+=1
        for i in range(ls1):
            freq2[ord(s2[i])-ord('a')]+=1
        if freq1==freq2:
            return True
        left = 0
        for right in range(ls1, ls2):
            freq2[ord(s2[right])-ord('a')]+=1
            freq2[ord(s2[left])-ord('a')]-=1
            if freq1==freq2:
                return True
            left+=1
        return False
        
        