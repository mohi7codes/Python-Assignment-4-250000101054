def largest(nums):
    return max(nums)
nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
if nums:
    print("Largest element:", largest(nums))
else:
    print("The list is empty.")