class Solution:
    def isValid(self, s: str) -> bool:
        stack = []

        for p in s:
            if p == ")":
                if not stack or stack.pop() != "(":
                    return False
            elif p == "}":
                if not stack or stack.pop() != "{":
                    return False
            elif p == "]":
                if not stack or stack.pop() != "[":
                    return False
            else:
                stack.append(p)
        
        if len(stack) == 0:
            return True
        else:
            return False