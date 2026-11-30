class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        store = [-1]*128
        left = long = 0
        for right, char in enumerate(s):
            idx = ord(char)
            if left <= store[idx]:
                left = store[idx] + 1
            long = max(long, right - left + 1)
            store[idx] = right
        return long