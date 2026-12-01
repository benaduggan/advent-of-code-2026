import sys


def main():
    result = 0
    inputFileName = "test-input.txt"
    if len(sys.argv) == 2 and sys.argv[1] == "full":
        inputFileName = "final-input.txt"

    counts = {}

    with open(inputFileName, "r") as file:
        for line in file.readlines():
            print()
            containerId = int(line.strip())
            print(containerId)

            if containerId in counts:
                counts[containerId] += 1
            else:
                counts[containerId] = 1

    print(counts)
    print(max(counts))
    sorted_dict = dict(sorted(counts.items(), key=lambda item: item[1]))
    print(sorted_dict)
    print(list(sorted_dict.keys())[-3:])
    top_three = list(sorted_dict.keys())[-3:]
    result = top_three[0] * top_three[1] * top_three[2]
    print(result)

main()
