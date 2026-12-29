class Solution:
    def isValid(self, s: str) -> bool:
        if len(s) % 2 != 0:
            return False

        stack = []

        for i in s:
            if i == "(":
                stack.append("a")
            elif i == "[":
                stack.append("b")
            elif i == "{":
                stack.append("c")
            else:
                if len(stack) == 0:
                    return False

                if i == ")" and stack[-1] == "a":
                    stack.pop()
                elif i == "]" and stack[-1] == "b":
                    stack.pop()
                elif i == "}" and stack[-1] == "c":
                    stack.pop()
                else:
                    return False

        return len(stack) == 0