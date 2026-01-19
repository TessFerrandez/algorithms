from typing import List


class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        available = []
        for token in tokens:
            if token in "+-/*":
                num2 = available.pop()
                num1 = available.pop()
                if token == "+":
                    available.append(num1 + num2)
                elif token == "-":
                    available.append(num1 - num2)
                elif token == "/":
                    available.append(int(num1 / num2))
                else:
                    available.append(num1 * num2)
            else:
                available.append(int(token))

        return available[-1]


solution = Solution()
assert solution.evalRPN(["2","1","+","3","*"]) == 9
assert solution.evalRPN(["4","13","5","/","+"]) == 6
assert solution.evalRPN(["10","6","9","3","+","-11","*","/","*","17","+","5","+"]) == 22
