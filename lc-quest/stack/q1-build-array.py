from typing import List


class Solution:
    def buildArray(self, target: List[int], n: int) -> List[str]:
        current = []

        current_num = 1
        ops = []
        current_idx = 0

        while current != target:
            current.append(current_num)
            ops.append("Push")
            if target[current_idx] != current_num:
                current.pop()
                ops.append("Pop")
            else:
                current_idx += 1
            current_num += 1

        return ops


solution = Solution()
assert solution.buildArray([1, 3], 3) == ["Push","Push","Pop","Push"]
assert solution.buildArray([1, 2, 3], 3) == ["Push","Push","Push"]
assert solution.buildArray([1, 2], 4) == ["Push", "Push"]
