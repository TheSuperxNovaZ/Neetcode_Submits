class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        store = {}
        left = long = 0
        for right in range(len(s)):
            store[s[right]] = store.get(s[right], 0) + 1
            while (right - left + 1) - max(store.values()) > k:
                store[s[left]] -= 1
                left += 1
            long = max(long, right - left + 1)
        return long