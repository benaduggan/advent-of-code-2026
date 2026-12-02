import sys

def main():
    result = 0
    inputFileName = "test-input.txt"
    searchList = "oygbvr"
    currentPos = "r"

    result = 0
    if len(sys.argv) == 2 and sys.argv[1] == "full":
        inputFileName = "final-input.txt"

    with open(inputFileName, "r") as file:
        for line in file.readlines():
            print(line)
            instructions = list(line)
            for instruct in instructions:
                if not instruct.strip():
                    break
                indexThing = searchList.index(instruct)
                result += indexThing + 1
                print(instruct)
                print(indexThing)
                print(searchList)
                searchList = searchList[indexThing+1:] + searchList[0:indexThing+1]
                print(searchList)
                print(result)

    print(f"ANSWER: {result}")


main()
