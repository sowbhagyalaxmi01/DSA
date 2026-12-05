# Insertion Sort
# Insertion Sort builds the sorted list one element at a time.
# Time Complexity: O(n²)

                   
# Algorithm Steps:
# Consider the first element as already sorted.
# Pick the next element (called Key).
# Compare the Key with elements on its left.
# Shift all larger elements one position to the right.
# Insert the Key into its correct position.
# Move to the next element.
# Repeat until all elements are inserted into their correct positions.



def insertion_sort(arr):
    # Start from second element
    for i in range(1, len(arr)):#[5, 4, 2, 1] i=1,2,3---4,5,2,1   --2,4,5,1

        # Current element
        key = arr[i]#4,,arr[2]=2   #arr[3]=1
        # Previous element(left element)
        j = i - 1#0--5,,1--5    #2--5
        # Shift bigger elements to the right
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]#--arr[1]=arr[0]--5,5,2,1  #arr[2]=arr[1]--4,5,5,1--4,4,5,1
            j -= 1                 #2,4,5,5   #2,4,4,5   #2,2,4,5 #
        # Insert key in correct position
        arr[j + 1] = key#--4,5,2,1#--2,4,5,1   #1,2,4,5
    return arr    
# Function call
print(insertion_sort( [5, 3, 4, 1]))


