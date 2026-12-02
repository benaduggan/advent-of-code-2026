import sys

# roygbv

# all the r
# all the v if there are vs
# all the bs if there are any
# then all the g
# then all the y
# then all the o

# there are no bs in my input

def main():
    result = 0
    inputFileName = "test-input.txt"
    searchList = "roygbv" * 10000000
    searchList = searchList[1:]
    # print(searchList)
    result = 0
    if len(sys.argv) == 2 and sys.argv[1] == "full":
        inputFileName = "final-input.txt"

    with open(inputFileName, "r") as file:
        for line in file.readlines():
            # print(line)
            sorted_alphabet = "rvbgyo"
            line = sorted(line, key=lambda word: [sorted_alphabet.index(c) if c in sorted_alphabet else -1 for c in word])
            instructions = line[1:]
            # print(instructions)
            for instruct in instructions:
                if not instruct.strip():
                    break
                # print(instruct)
                # print(searchList)
                indexThing = searchList.index(instruct)
                # print(indexThing)
                result += indexThing + 1
                searchList = searchList[indexThing + 1:]
                # print(result)

    print(f"ANSWER: {result}")


main()

