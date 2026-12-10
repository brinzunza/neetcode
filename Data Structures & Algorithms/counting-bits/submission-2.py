
class Solution:
    def countBits(self, n: int) -> List[int]:
        memo = {0: 0}

        def dfs(val):
            if val in memo:
                return memo[val]

            highest = 1
            while highest * 2 <= val:
                highest *= 2

            memo[val] = 1 + dfs(val - highest)
            return memo[val]

        result = []
        for i in range(n + 1):
            result.append(dfs(i))

        return result
