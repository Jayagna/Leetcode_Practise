class Solution:
    def evalRPN(self, tokens: list[str]) -> int:
        stack = []

        for num in tokens:
            if num == "+":
                first = stack.pop()
                second = stack.pop()
                result = first + second
                stack.append(result)
            elif num == "*":
                first = stack.pop()
                second = stack.pop()
                result = first * second
                stack.append(result)
            elif num == "-":
                first = stack.pop()
                second = stack.pop()
                result = second - first
                stack.append(result)
            elif num == "/":
                first = stack.pop()
                second = stack.pop()
                if (first < 0 and second > 0 and second%first != 0) or (first > 0 and second <0 and second%first != 0):
                    result = second//first + 1
                else:
                    result = second//first
                stack.append(result)
            else:
                stack.append(int(num))
        return stack[-1]