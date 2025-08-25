from typing import List


class Solution:
    # sliding window
    def longestSubarray(self, nums: List[int]) -> int:
        '''
        Find the length of the longest sub array of 1s that can be obtained
        by deleting one element from the array.
        '''
        zero_count = 0
        longest_window = 0
        start = 0

        for i, num in enumerate(nums):
            if num == 0:
                zero_count += 1

            # shrink the window until the count of zeros
            # is less than or equal to 1
            while zero_count > 1:
                if nums[start] == 0:
                    zero_count -= 1
                start += 1

            longest_window = max(longest_window, i - start)

        return longest_window


    def longestSubarray_old(self, nums: List[int]) -> int:
        ones_groups = []

        ones_count = 0
        for num in nums:
            if num == 1:
                ones_count += 1
            else:
                ones_groups.append(ones_count)
                ones_count = 0
        ones_groups.append(ones_count)

        # If ones_groups has length 1, it means the input array contains only 1s or only 0s.
        if len(ones_groups) == 1:
            # If there are no 1s, return 0
            return max(ones_groups[0] - 1, 0)

        max_length = 0
        for i in range(len(ones_groups)):
            if i > 0:
                max_length = max(max_length, ones_groups[i] + ones_groups[i - 1])
        return max_length


solution = Solution()
assert(solution.longestSubarray([1, 1, 0, 1]) == 3)
assert(solution.longestSubarray([0, 1, 1, 1, 0, 1, 1, 0, 1]) == 5)
assert(solution.longestSubarray([1, 1, 1]) == 2)