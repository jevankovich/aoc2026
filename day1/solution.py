#! /usr/bin/env python3
import sys

def part1(lines):
	d = {}
	for l in lines:
		x = int(l)
		d[x] = d.get(x, 0) + 1

	s = sorted(((v, k) for k, v in d.items()))
	_, a = s[-1]
	_, b = s[-2]
	_, c = s[-3]

	return a * b * c

def part2(lines):
	d = {}
	for l in lines:
		x = int(l)
		d[x] = d.get(x, 0) + 1

	s = sorted(((v, k) for k, v in d.items()))
	_, a = s[0]
	_, b = s[1]
	_, c = s[2]

	return a * b * c

def main():
	with open(sys.argv[1]) as f:
		lines = list(f)

	print(part1(lines))
	print(part2(lines))

if __name__ == '__main__':
	main()