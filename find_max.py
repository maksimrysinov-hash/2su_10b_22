import time
nums=[2, 5, 7, 6, 4, 13, 11, 8]

def find_max(nums):
    largest=nums[0]
    for num in nums:
        if num>largest:
            largest=num
    return largest

start = time.perf_counter()

print(find_max(nums))

end = time.perf_counter()
print(f"{end - start:.8f}")