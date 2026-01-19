from math import sqrt


class Solution:
    def countTriples(self, n: int) -> int:
        def is_square(num):
            num_root = int(sqrt(num))
            return num == num_root ** 2

        max_sum = n ** 2

        triples = 0

        for i in range(1, n):
            for j in range(i, n):
                sq_sum = i ** 2 + j ** 2
                if sq_sum > max_sum:
                    continue
                if is_square(sq_sum):
                    if i == j:
                        triples += 1
                    else:
                        triples += 2

        return triples


solution = Solution()
assert solution.countTriples(5) == 2
assert solution.countTriples(10) == 4