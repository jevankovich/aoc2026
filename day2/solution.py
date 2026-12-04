#! /usr/bin/env python3
import sys

def part1(prog):
	WAYPOINTS = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
	pos = 'r'
	dist = 0
	for inst in prog:
		if inst == pos:
			dist += 6
		else:
			dist += (WAYPOINTS[inst] - WAYPOINTS[pos]) % 6
			pos = inst
	return dist

def part2(prog):
	WAYPOINTS = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
	DISTS = {'r': 6, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
	prog = sorted(prog, key=lambda k: DISTS[k], reverse=True)

	return part1(prog)

examples1 = ['obbvb', 'roygbv', 'vbgyor', 'vvvvvv']
examples2 = ['rybryb', 'vrvbvg', 'groovyyoyo', 'roygbvroygbvroygbv']

def main():
	if len(sys.argv) < 2:
		for example in examples1:
			print(part1(example))
		print()

		for example in examples2:
			print(part2(example))
		return

	with open(sys.argv[1]) as f:
		line = next(f)
	line = line.strip()

	print(part1(line))
	print(part2(line))

if __name__ == '__main__':
	main()