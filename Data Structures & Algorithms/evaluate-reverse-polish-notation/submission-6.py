class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        calc_stack = []
        for token in tokens: 
            if token == "+" or token == "-" or token == "/" or token == "*": 
                b = calc_stack.pop() 
                a = calc_stack.pop()
            if token == "+": 
                calc_stack.append(a+b)
            elif token == "-": 
                calc_stack.append(a-b)
            elif token == "/": 
                calc_stack.append(int(a/b))
            elif token == "*": 
                calc_stack.append(a*b)
            
            else: 
                calc_stack.append(int(token))
        
        return calc_stack[0]
            
                