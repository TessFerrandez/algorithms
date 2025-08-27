from typing import List


class Solution:
    # greedy2
    def maximumTripletValue(self, nums: List[int]) -> int:
        '''
        Similar to approach 3,
        if we fix k, then the value of the triplet
        is maximized when nums[i] − nums[j] takes the
        maximum value.

        We can use i_max to maintain the maximum value
        of nums[i] and d_max to maintain the maximum value
        of nums[i] − nums[j].

        During the enumeration of k, update d_max and i_max.
        '''
        result, i_max, diff_max = 0, 0, 0

        for num_k in nums:
            result = max(result, diff_max * num_k)
            diff_max = max(diff_max, i_max - num_k)
            i_max = max(i_max, num_k)

        return result


    # greedy + prefix/suffix
    def maximumTripletValue_greedy_plus_prefix_suffix(self, nums: List[int]) -> int:
        n = len(nums)
        left_max = [0] * n
        right_max = [0] * n

        for i in range(1, n):
            left_max[i] = max(left_max[i - 1], nums[i - 1])
            right_max[n - 1 - i] = max(right_max[n - i], nums[n - i])

        result = 0
        for j in range(1, n - 1):
            result = max(result, (left_max[j] - nums[j]) * right_max[j])
        return result


    # greedy
    def maximumTripletValue_greedy(self, nums: List[int]) -> int:
        '''
        when j and k in the triplet (i, j, k) are fixed
        given the formula (nums[i]-nums[j])*nums[k]
        this is maximized when nums[i] takes the maximum
        value in the interval [0, j)

        use two nested loops to enumerate k and j, while using m to
        maintain the maximum value of [0, j)

        return the maximum value of all (m - nums[j]) * nums[k]
        if all are negative, return 0
        '''
        n = len(nums)
        result = 0

        for k in range(2, n):
            max_prefix = nums[0]
            for j in range(1, k):
                result = max(result, (max_prefix - nums[j]) * nums[k])
                max_prefix = max(max_prefix, nums[j])

        return result


    # brute force
    def maximumTripletValue_brute(self, nums: List[int]) -> int:
        result = 0

        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                for k in range(j + 1, len(nums)):
                    result = max(result, (nums[i] - nums[j]) * nums[k])
        return result


solution = Solution()
assert solution.maximumTripletValue([12, 6, 1, 2, 7]) == 77
assert solution.maximumTripletValue([1, 10, 3, 4, 19]) == 133
assert solution.maximumTripletValue([1, 2, 3]) == 0
