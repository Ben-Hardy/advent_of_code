with open('input/input.txt') as f:
	lines = f.read().split("\n")
	for line in lines:
		print(line)

	square_count = 0
	size = len(lines[0])
	sqsize = list(range(1,size))

	for s in sqsize:
		for i in range(size - s):
			for j in range(size - s):	
				result = [lines[i][j], lines[i + s][j], lines[i][j + s], lines[i + s][j + s]]
				if len(set(result)) == 1 and list(result)[0] == "#":
					square_count += 1

	print(square_count)