import sys


def find_next_largest_digit(seq, depth, result) -> list[str]:
    if depth == 1:
        first_value = max(seq)
        max_pos = seq.index(first_value)
        result.append(first_value)
        return result

    nums_except_needed_for_depth = seq[: -(min([depth - 1]))]
    print("DEPTH", depth)
    print("ORIGINAL_SEQ", seq)
    print("WORKING_SEQ", nums_except_needed_for_depth)
    print()

    first_value = max(nums_except_needed_for_depth)
    max_pos = nums_except_needed_for_depth.index(first_value)
    result.append(first_value)
    return find_next_largest_digit(seq[max_pos + 1 :], depth - 1, result)


def main():
    inputFileName = "test-input.txt"
    if len(sys.argv) == 2 and sys.argv[1] == "full":
        inputFileName = "final-input.txt"

    answers = []
    with open(inputFileName, "r") as file:
        for line in file.readlines():
            nums = [int(i) for i in line.strip()]
            result = find_next_largest_digit(nums, 12, [])
            print(answers.append(int("".join(str(x) for x in result))))
            print()
            print()

    print(f"ANSWERS: {answers}")
    print(f"FINAL ANSWER: {sum(answers)}")


main()
