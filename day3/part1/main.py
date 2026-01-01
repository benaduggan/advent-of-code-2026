import sys


def main():
    result = 0
    inputFileName = "test-input.txt"
    if len(sys.argv) == 2 and sys.argv[1] == "full":
        inputFileName = "final-input.txt"

    answers = []
    with open(inputFileName, "r") as file:
        for line in file.readlines():
            nums = [int(i) for i in line.strip()]
            nums_except_last = nums[:-1]
            first_value = max(nums_except_last)
            print(nums)
            print(nums_except_last)

            print(first_value)
            max_pos = nums_except_last.index(first_value)
            print(max_pos)
            second_value_list = nums[max_pos + 1 :]
            print(second_value_list)
            second_value = max(second_value_list)
            print(second_value)
            answers.append(int(f"{first_value}{second_value}"))
            print()
            print()

    print(f"ANSWERS: {answers}")
    print(f"FINAL ANSWER: {sum(answers)}")


main()
