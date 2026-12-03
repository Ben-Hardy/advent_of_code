with open('input/smallinput.txt') as f:
	lines = f.read().split("\n")
	print(lines)

	for line in lines:
		big_str = list("roygbv" * len(line))
		#print(big_str)

		total = 0
		idx = 0
		score = 1
		for cur in list(line):
			idx += 1
			while cur != big_str[idx]:
				score += 1
				idx += 1
			total += score
			score = 1
		print(f"{line}: {total}")