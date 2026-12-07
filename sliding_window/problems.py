# Maximum Sum Subarray of Size K

def max_sum(arr, k):
    window_sum = sum(arr[:k])
    max_sum = window_sum

    for i in range(k, len(arr)):
        window_sum += arr[i]
        window_sum -= arr[i-k]

        max_sum = max(max_sum, window_sum)

    return max_sum


arr = [2, 1, 5, 1, 3, 2]
k = 3

print(max_sum(arr, k))



#Find the minimum sum of 3 neighbouring numbers in [5, 2, 8, 1, 3].
def min_sum(nums,k):
    window=sum(nums[:k])
    minimum=window
    for i in range(k,len(nums)):
        window+=nums[i]
        window-=nums[i-k]
        minimum=min(minimum,window)
    return minimum
print(min_sum([5, 2, 8, 1, 3],3))    


# Find the maximum average of k neighbouring numbers.
def max_avg(nums, k):
    window = sum(nums[:k])        # sum
    best = window / k             # average

    for i in range(k, len(nums)):
        window += nums[i]
        window -= nums[i - k]
        current = window / k      # don't overwrite window
        best = max(best, current)

    return best

print(max_avg([1, 12, -5, -6, 50, 3], 4))   # 12.75



def max_avg(nums, k):
    window = sum(nums[:k])
    max_sum = window

    for i in range(k, len(nums)):
        window += nums[i]
        window -= nums[i - k]
        max_sum = max(max_sum, window)

    return max_sum / k       # divide only here(the biggest sum also gives the biggest average. So divide once, at the end).

print(max_avg([1, 12, -5, -6, 50, 3], 4))   # 12.75




#Find the maximum number of vowels in any substring of length k.
def max_vowels(s, k):
    vowels = "aeiou"

    # Step 1: count vowels in the first window
    count = 0
    for ch in s[:k]:
        if ch in vowels:
            count += 1
    best = count

    # Step 2: slide the window
    for i in range(k, len(s)):
        if s[i] in vowels:        # comes in
            count += 1
        if s[i - k] in vowels:    # goes out
            count -= 1

        # Step 3: update the answer
        best = max(best, count)

    return best

print(max_vowels("abciiidef", 3))   # 3



#find the maximum number of even numbers in any k neighbouring elements.
def max_even(nums,k):
    count=0
    for num in nums[:k]:
        if num%2==0:
            count+=1
    max_even=count
    for i in range(k,len(nums)):
        if nums[i]%2==0:
            count+=1
        if nums[i-k] %2==0:
            count-=1
        max_even=max(max_even,count)
    return max_even
print(max_even([2, 4, 1, 3, 6, 8, 10],4))