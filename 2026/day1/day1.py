import math

with open('input/input.txt') as f:
	lines = list(map(int, f.read().split("\n")))
	uniques = list(set(lines))
	
	result = {}
	for item in uniques:
		result[item] = lines.count(item)

	product = math.prod((sorted(result, key=result.get, reverse=True)[0:3]))
	print(product)
	