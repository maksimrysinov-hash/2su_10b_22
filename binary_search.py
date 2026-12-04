import time

nums=[2, 5, 7, 6, 4, 13, 11, 8]

def binary_search(nums, tar):
    low = 0
    high = len(nums) - 1
    while low <= high:
        mid = (low + high) // 2
        if nums[mid] == tar:
            return mid
        elif nums[mid] < tar:
            low = mid + 1
        else:
            high = mid - 1
    return -1

start = time.perf_counter()
print(binary_search(nums, 6))
end = time.perf_counter()
print(f"{end - start:.8f}")