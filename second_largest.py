nums = [int(x) for x in input("Enter numbers separated by spaces: ").split()]
unique_nums = sorted(set(nums))

if len(unique_nums) < 2:
    print("Need at least two distinct numbers.")
else:
    print("Second largest:", unique_nums[-2])
