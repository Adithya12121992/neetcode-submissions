class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        # this is a classic example of a monotonic stack
        res = [0]*len(temperatures)
        stack = []
        for i, temp in enumerate(temperatures):
            while stack and stack[-1][1]<temp:
                indx, _ = stack.pop()
                res[indx] = (i-indx)
            stack.append((i, temp))
        return (res)