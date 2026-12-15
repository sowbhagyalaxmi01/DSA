#LeetCode 1732 – Find the Highest Altitude
class Solution:
    def largestAltitude(self, gain: list[int]) -> int:

        prefix = [0] * (len(gain) + 1)

        for i in range(1, len(gain) + 1):
            prefix[i] = prefix[i-1] + gain[i-1]

        return max(prefix)


#LeetCode 2574 – Left and Right Sum Differences
class Solution:
    def leftRightDifference(self, nums: list[int]) -> list[int]:

        total = sum(nums)
        left = 0
        ans = []

        for i in range(len(nums)):
            right = total - left - nums[i]

            ans.append(abs(left - right))

            left += nums[i]

        return ans    