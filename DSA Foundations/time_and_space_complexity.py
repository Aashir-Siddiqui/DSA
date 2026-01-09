import time

start = time.time()

total = 0

for i in range(100000):
    total += 1

end = time.time()

print("Time taken:", end - start)

l = [1,2,3,4,5]

# Problem = 1  constant
print(l[0])

# Problem = 2  linear
sum = 0

for item in l:
    sum += item
    print("Sum:", sum)

product = 1
for item in l:
    product *= item
    print("Product:", product)
    
# Problem = 3  quadratic
for i in l:
    for j in l:
        print("{}, {}".format(i, j))

# Problem = 4  logarithmic
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1
sorted_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
target = 7
result = binary_search(sorted_list, target)
print("Element found at index:", result)
