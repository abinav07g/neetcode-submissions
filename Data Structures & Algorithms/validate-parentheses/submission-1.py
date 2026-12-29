class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        code = ""
        for i in s:
            if i == "(":
                code += "a"
            elif i == ")":
                code += "A"
            elif i == "[":
                code += "b"
            elif i == "]":
                code += "B"
            elif i == "{":
                code += "c"
            elif i == "}":
                code += "C"

        stack = []

        for i in code:
            if i.islower():
                stack.append(i)
            else:
                if len(stack) == 0 or stack[-1].upper() != i:
                    return False
                stack.pop()

        return len(stack) == 0