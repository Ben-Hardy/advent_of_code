import math

with open('input/input.txt') as f:
	nums = list(map(int, f.read().split("\n")))
	uniques = list(set(nums))
	
	result = {}
	for item in uniques:
		result[item] = nums.count(item)

	product = math.prod((sorted(result, key=result.get)[0:3]))
	print(product)
