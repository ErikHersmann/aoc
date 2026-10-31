nums = [1, 2, 3]

end = int(input())
if end < 3:
    nums = nums[:end]
else:
    for idx in range(3, end):
        nums.append(sum(nums[idx-3:idx]))
print("\n".join([str(c) for c in nums]))