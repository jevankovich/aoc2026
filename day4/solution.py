#! /usr/bin/env python3
import sys

def barcode(line):
	for length in range(1, len(line)):
		flag = False
		inst = ['?'] * length
		for i in range(len(line)):
			if inst[i % length] == '?':
				inst[i % length] = line[i]
			elif line[i] != '?' and inst[i % length] != line[i]:
				flag = True
				break

		if not flag:
			return length

	return len(line)

def part1(lines):
	ANY = {'r', 'o', 'y', 'g', 'b', 'v'}
	count = 0
	for line in lines:
		count += barcode(line)

	return count

def part2(lines):
	return barcode(''.join(lines))

def main():
	with open(sys.argv[1]) as f:
		lines = list(map(str.strip, f))

	print(part1(lines))
	print(part2(lines))

if __name__ == '__main__':
	main()
