import sys


def min_moves_to_the_same_number(nums_file):
    with open(nums_file, 'r') as f:
        nums = list(map(int, f.read().splitlines()))

    nums.sort()
    target = nums[len(nums) // 2]
    min_moves = 0

    for num in nums:
        min_moves += abs(num - target)

    if min_moves > 20:
        print('20 ходов недостаточно для приведения всех элементов массива к одному числу')
    else:
        print(min_moves)


nums_file = sys.argv[1]

min_moves_to_the_same_number(nums_file)
