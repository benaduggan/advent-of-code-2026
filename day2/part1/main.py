import sys

def main():
    result = 0
    inputFileName = "test-input.txt"
    searchList = "roygbv" * 1000
    searchList = searchList[1:]
    print(searchList)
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
                print(instruct)
                print(searchList)
                indexThing = searchList.index(instruct)
                print(indexThing)
                result += indexThing + 1
                searchList = searchList[indexThing + 1:]
                print(result)

    print(f"ANSWER: {result}")


main()

