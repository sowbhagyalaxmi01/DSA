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


#Longest Subarray with Sum Less Than or Equal to K
def longest_subarray(nums, k):
    left = 0
    total = 0
    maximum = 0

    for right in range(len(nums)):
        total += nums[right]

        while total > k:
            total -= nums[left]
            left += 1

        maximum = max(maximum, right - left + 1)

    return maximum


print(longest_subarray([2, 1, 3, 2, 1, 1], 5))



#Longest Substring Without Repeating Characters
class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        left = 0
        maximum = 0
        seen = set()

        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1

            seen.add(s[right])

            maximum = max(maximum, right - left + 1)

        return maximum


#Max Consecutive Ones II
class Solution:
    def findMaxConsecutiveOnes(self, nums: list[int]) -> int:
        count = 0
        maximum = 0

        for i in range(len(nums)):
            if nums[i] == 1:
                count += 1
            else:
                count = 0

            maximum = max(maximum, count)

        return maximum