#! /usr/bin/env python3
import sys

def part1(map):
	height = len(map)
	width = len(map[0])

	squares = 0
	for y in range(height):
		for x in range(width):
			if map[y][x] == '#':
				horizon = min(height - y, width - x)
				for d in range(1, horizon):
					if map[y + d][x] == '#' and map[y][x + d] == '#' and map[y + d][x + d] == '#':
						squares += 1

	return squares

def part2(map):
	height = len(map)
	width = len(map[0])

	squares = 0
	for y in range(height):
		for x in range(width):
			if map[y][x] == '#':
				for dx in range(1, width - x):
					for dy in range(0, min(height - y, x + 1)):
						try:
							if map[y + dy][x + dx] == '#' and map[y + dx][x - dy] == '#' and map[y + dy + dx][x + dx - dy] == '#':
								squares += 1
						except IndexError:
							pass

	return squares
	pass

def main():
	with open(sys.argv[1]) as f:
		lines = list(map(str.strip, f))

	print(part1(lines))
	print(part2(lines))

if __name__ == '__main__':
	main()
