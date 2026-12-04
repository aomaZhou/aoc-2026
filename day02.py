import sys
from collections import Counter 
def parse(text):

    return list(text)
def part1(data):
    distance=0
    last="r"
    global index
    index = {"r":0,"o":1,"y":2,"g":3,"b":4,"v":5}
    for i in data:
        if index[last]<index[i]:
            distance+=index[i]-index[last]
        else:
            distance+=6-(index[last]-index[i])
        last = i
    return distance

def part2(data):
    sum=0
    for letter, frequency in Counter(data).most_common():
        sum+=frequency
    return sum*6-5

if __name__=="__main__":

    path =sys.argv[1] if len(sys.argv)>1 else "inputs/day02.txt"
    data = parse(open(path).read())
    print("Part 1:", part1(data))
    print("Part 2:", part2(data)) 
