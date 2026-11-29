class Solution:
    def minOperations(self, logs: List[str]) -> int:
        res = 0
        for operation in logs:
            match (operation):
                case '../':
                    res = max(0, res - 1)
                case './':
                    pass
                case _:
                    res += 1
        return res
        