class Solution:
    def carFleet(self, target: int, position: list[int], speed: list[int]) -> int:
        combined = []
        for pos,v in zip(position,speed):
            combined.append([pos,v])

        combined.sort(key = lambda x: x[0], reverse = True)

        stack = []
        fleets = 0

        for pos,v in combined:
            time = (target-pos)/v

            if not stack or time > stack[-1]:
                stack.append(time)
                fleets += 1

        return fleets