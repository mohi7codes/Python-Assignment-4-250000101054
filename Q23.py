def avg(nums):
    if not nums:
        return 0
    return sum(nums) / len(nums)
nums = [float(x) for x in input("Enter numbers separated by spaces: ").split()]
if nums:
    print("Average:", avg(nums))
else:
    print("The list is empty.")