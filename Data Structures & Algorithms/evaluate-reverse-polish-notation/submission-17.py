class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        stack = []
        for elem in tokens:
            if elem not in {"+", "-", "*", "/"}:
                stack.append(int(elem))
            else:
                no_2 = int(stack.pop())
                no_1 = int(stack.pop())
                res = 0 
                if elem == '+':
                    res = no_1 + no_2
                elif elem == '-':
                    res = no_1 - no_2
                elif elem == '*':
                    res = no_1 * no_2
                elif elem == '/':
                    res = no_1 / no_2
                    if res<0:
                        res = math.ceil(res)
                    else:
                        res = math.floor(res)
                stack.append(res)
        return stack[0]