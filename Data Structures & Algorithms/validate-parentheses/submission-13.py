class Solution:
    def isValid(self, s: str) -> bool:
        pair = {"}": "{", "]": "[", ")": "("}
        stack = []
        for char in s:
            if char not in pair:
                stack.append(char)
            elif stack and pair[char] == stack[-1]:
                stack.pop()
            else:
                return False
        return not stack
            