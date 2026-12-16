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


# Longest subarray sum is k
def long_subarr(arr,k):
    pref_sum =0
    res_max = 0
    pref_map= {}
    for i in range(len(arr)):
        pref_sum+=arr[i]
        if pref_sum ==k:
            res_max = i+1
        if (pref_sum-k) in pref_map:
            length = i-pref_map[pref_sum-k]
            res_max = max(res_max,length)
        if pref_sum not in pref_map:
            pref_map[pref_sum]=i
    return res_max
arr = list(map(int,input().split()))
k=int(input())
print(long_subarr(arr,k))g        