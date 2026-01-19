from typing import List


class Solution:
    def exclusiveTime(self, n: int, logs: List[str]) -> List[int]:
        func_times = [0] * n
        stack = []

        for log in logs:
            func, op, time = log.split(':')
            func = int(func)
            time = int(time)
            if op == "start":
                stack.append((time, 0))
            else:
                curr_time, child_time = stack.pop()
                duration = time - curr_time + 1 - child_time
                func_times[func] += duration
                if stack:
                    prev_start, prev_child = stack.pop()
                    stack.append((prev_start, prev_child + time - curr_time + 1))

        return func_times


solution = Solution()
assert solution.exclusiveTime(2, ["0:start:0","1:start:2","1:end:5","0:end:6"]) == [3, 4]
assert solution.exclusiveTime(1, ["0:start:0","0:start:2","0:end:5","0:start:6","0:end:6","0:end:7"]) == [8]
assert solution.exclusiveTime(2, ["0:start:0","0:start:2","0:end:5","1:start:6","1:end:6","0:end:7"]) == [7, 1]