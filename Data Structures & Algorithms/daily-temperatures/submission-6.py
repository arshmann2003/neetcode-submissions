class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        res = [0] * len(temperatures)

        # decreasing stack
        stack = []

        for i in range(len(temperatures)):
            while stack and temperatures[i] > stack[-1][0] :
                colderDay = stack.pop()
                res[colderDay[1]] = i - colderDay[1]

            stack.append([temperatures[i], i])

        return res


