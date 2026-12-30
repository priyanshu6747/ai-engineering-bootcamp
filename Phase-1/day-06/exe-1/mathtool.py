# [x] mathtools.py has average(nums) and biggest(nums)
# [x] mathtools.py has a test print inside if __name__ == "__main__":
# [x] main.py imports mathtools in all 3 ways and uses each
# [x] running main.py does NOT show mathtools' test print

def average(nums):
    return sum(nums)/len(nums)

def biggest(nums):
    if not nums:
        return None
    largest = nums[0]
    for i in nums:
        if i > largest:
            largest = i
    return largest


if __name__ == "__main__":
    print(average([1,2,3]))




