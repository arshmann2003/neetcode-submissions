class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)
        stack = []

        for i, temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                colderTemp = stack.pop()
                res[colderTemp[1]] = i - colderTemp[1]
            stack.append([temp, i])
        
        return res



        



