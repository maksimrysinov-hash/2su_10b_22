import time

nums=[2, 5, 7, 6, 4, 13, 11, 8]
def linear_search(nums, tar):
    for i in range(len(nums)):
        if tar == nums[i]:
            return i
    return -1

start = time.perf_counter()

print(linear_search(nums, 10))

end = time.perf_counter()
print(f"{end - start:.8f}")
