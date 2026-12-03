class Solution:
    def isValid(self, s: str) -> bool:
        dict1 = {')':'(', '}':'{', ']':'['}
        stack = []
        for elem in s:
            print(stack)
            if elem not in dict1.keys():
                stack.append(elem)
            else:
                if stack and dict1[elem] == stack[-1]:
                    stack.pop()
                else:
                    return False
        return not stack