class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def calculate(num1:int, num2:int, operand:str):
            if operand == "+": return num1+num2
            elif operand == "-": return num1-num2
            elif operand == "*": return num1*num2
            elif operand == "/": return num1/num2
      
        stack = []

        operand = set(["+", "-", "*", "/"])
        for token in tokens:
            if token in operand: # pop top 2 elements, perform operation and append result
                num2 = int(stack.pop())
                num1 = int(stack.pop())
                stack.append(calculate(num1, num2, token))
            else:
                stack.append(token) # append number
        
        return int(stack[-1])