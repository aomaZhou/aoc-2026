import sys
from collections import Counter

def parse(text):
    return text.strip().splitlines()
def part1(data):
    product = 1
    targets = Counter(data).most_common(3)
    for value, frequency in targets:
        product *= int(value)
    return product
def part2(data):
    product = 1
    targets = Counter(data).most_common()[-3:]
    for value, frequency in targets:
        product *= int(value)
    return product
if __name__=="__main__":
    path =sys.argv[1] if len(sys.argv)>1 else "inputs/day01.txt"
    data = parse(open(path).read())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data)) 