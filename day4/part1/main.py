import sys


def main():
    result = 0
    inputFileName = "test-input.txt"
    if len(sys.argv) == 2 and sys.argv[1] == "full":
        inputFileName = "final-input.txt"

    with open(inputFileName, "r") as file:
        for line in file.readlines():
            print(line)

    print(f"ANSWER: {result}")


main()

# should be able to for each #
#check for every size square to the right and down, expanding, mathematically

# ingest into 2d array
# for row in rows:
    # if current row is the last row, skip it.
    # for col in cols:
        # if current spot is not a #, skip it.
        # amountToCheckRight = current col - total width
        # amountToCheckDown = current row - total rows
        # maybe each loop is actually slicing out the 2d array and checking if the corners are #
        # we need to check for current col to the last col and next row to the last row.
