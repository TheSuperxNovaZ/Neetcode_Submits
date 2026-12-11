class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        seen = {}
        left = long = max_values = 0
        for right in range(len(s)):
            seen[s[right]]=seen.get(s[right], 0)+1
            max_values = max(max_values, seen[s[right]])
            while (right - left + 1)-max_values >k:
                seen[s[left]]-=1
                left+=1
            long = max(long, right-left+1)
        return long
