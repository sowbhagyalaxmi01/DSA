#array input
arr=list(map(int,input().split()))

#create empty prefix array
prefix=[0]*len(arr)

#store first element
prefix[0]=arr[0]

#remanining prefixsum
for i in range(1,len(arr)):
    prefix[i]=prefix[i-1]+arr[i]


#find sum of idx
left=int(input())
right=int(input())

if left==0:
    print(prefix[right])
else:
    print(prefix[right]-prefix[left-1])    