import time
nums=[2, 5, 7, 6, 4, 13, 11, 8]
def bubble_sort(nums):
    n = len(nums)
    for i in range(n-1):
        swapped = False
        for j in range(n-i-1):
            if nums[j] > nums[j+1]:
                nums[j], nums[j+1] = nums[j+1], nums[j]
                swapped = True
        if not swapped:
            break
    return nums

start = time.perf_counter()
print(bubble_sort(nums))
end = time.perf_counter()
print(f"{end - start:.8f}")