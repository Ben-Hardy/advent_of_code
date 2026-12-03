def build_max_str(in_line):
	dist_dict = {'o': 1,'y': 2,'g': 3,'b': 4,'v': 5,'r': 6}
	chars = sorted(in_line, key=lambda w: [dist_dict.get(i, ord(i)) for i in w])
	return "".join(chars[::-1])

with open('input/input.txt') as f:
	lines = f.read().split("\n")
	print(lines)

	for line in lines:
		big_str = list("roygbv" * len(line))
		#print(big_str)

		max_line = build_max_str(line)

		total = 0
		idx = 0
		score = 1
		for cur in list(max_line):
			idx += 1
			while cur != big_str[idx]:
				score += 1
				idx += 1
			total += score
			score = 1
		print(f"{line}: {total}")