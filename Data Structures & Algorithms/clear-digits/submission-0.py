class Solution:
    def clearDigits(self, s: str) -> str:
        stack = []
        for c in s:
            stack.append(c)
            if len(stack) >= 2 and stack[-1].isdigit() and stack[-2].isalpha():
                stack.pop()
                stack.pop()
        return "".join(stack)
