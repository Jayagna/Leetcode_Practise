class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        stack = []
        res = [0]*len(temperatures)

        for index,temp in enumerate(temperatures):
            if not stack:
                stack.append([temp,index])
                continue
            elif temp > stack[-1][0]:
                while stack and temp>stack[-1][0]:
                    old_temp,old_index = stack.pop()
                    res[old_index] = index - old_index
            stack.append([temp,index])

        return res