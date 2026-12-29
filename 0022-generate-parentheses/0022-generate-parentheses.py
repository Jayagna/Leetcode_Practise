class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        res = []

        def backtrack(opened, closed, cur):
            if opened == closed == n:                      # 1. when is the string complete?
                res.append(cur)
                return
            if opened < n:                      # 2. when can we add "("?
                backtrack(opened + 1, closed, cur + "(")
            if closed < opened:                      # 3. when can we add ")"?
                backtrack(opened, closed + 1, cur + ")")

        backtrack(0, 0, "")
        return res