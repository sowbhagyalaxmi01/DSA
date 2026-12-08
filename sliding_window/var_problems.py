#Minimum Size Subarray Sum
# Given an array of positive integers nums and a target value, find the minimum length of a continuous subarray whose sum is greater than or equal to the target.


class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:

        left = 0
        total = 0
        minimum = float('inf')

        for right in range(len(nums)):

            total += nums[right]

            while total >= target:

                length = right - left + 1

                minimum = min(minimum, length)

                total -= nums[left]
                left += 1

        if minimum == float('inf'):
            return 0

        return minimum