import sys

def parse(text):
    return text.strip().splitlines()
def part1(data):
    count = {i: data.count(i) for i in set(data)}
    product = 1
    maximum = 0
    for i in range(3):
        for i in count:
            if count[i]==max(count.values()):
                product*=int(i)
                maximum = i
                break
        del count[maximum]
    return product
def part2(data):
    count = {i: data.count(i) for i in set(data)}
    product = 1
    minimum = 0
    for i in range(3):
        for i in count:
            if count[i]==min(count.values()):
                product*=int(i)
                minimum = i
                break
        del count[minimum]
    return product
if __name__=="__main__":
    path =sys.argv[1] if len(sys.argv)>1 else "inputs/day01.txt"
    data = parse(open(path).read())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))