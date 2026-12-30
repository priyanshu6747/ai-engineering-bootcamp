#[x] returns the total, average and largest as three values
#[x] unpack them in one line
#[x] for an empty list print 0,0,none

def stats(nums):
    if not nums:
        return 0,0,None
    total = sum(nums)
    return total, total/len(nums), max(nums)

total,average,largest = stats([2,3,4,5,6,7])
print(f"total:{total}, average:{average}, largest:{largest}")

total,average,largest = stats([])
print(f"total:{total}, average:{average}, largest:{largest}")