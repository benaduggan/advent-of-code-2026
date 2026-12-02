import sys

# roygbv

# all the r
# all the v if there are vs
# all the bs if there are any
# then all the g
# then all the y
# then all the o

# there are no bs in my input, but I don't think that causes issues here

def main():
    result = 0
    inputFileName = "test-input.txt"
    searchList = "oygbvr"
    result = 0
    if len(sys.argv) == 2 and sys.argv[1] == "full":
        inputFileName = "final-input.txt"

    with open(inputFileName, "r") as file:
        for line in file.readlines():
            sorted_alphabet = "rvbgyo"
            line = sorted(line, key=lambda word: [sorted_alphabet.index(c) if c in sorted_alphabet else -1 for c in word])
            instructions = line[1:]
            for instruct in instructions:
                if not instruct.strip():
                    break
                indexThing = searchList.index(instruct)
                result += indexThing + 1
                searchList = searchList[indexThing+1:] + searchList[0:indexThing+1]

    print(f"ANSWER: {result}")


main()
# 6313
