import sys


def task1(n1, m1, n2, m2):
    list1 = list(range(1, n1 + 1))
    list2 = list(range(1, n2 + 1))

    start1 = 0
    start2 = 0

    res1 = []
    res2 = []

    finished1 = False
    finished2 = False

    while not (finished1 and finished2):
        if not finished1:
            circle1 = []
            idx1 = start1
            for _ in range(m1):
                circle1.append(list1[idx1])
                idx1 = (idx1 + 1) % len(list1)
            res1.append(circle1[0])
            start1 = (idx1 - 1) % n1
            if start1 == 0:
                finished1 = True

        if not finished2:
            circle2 = []
            idx2 = start2
            for _ in range(m2):
                circle2.append(list2[idx2])
                idx2 = (idx2 + 1) % len(list2)
            res2.append(circle2[0])
            start2 = (idx2 - 1) % n2
            if start2 == 0:
                finished2 = True

    return ''.join(str(num) for num in res1) + ''.join(str(num) for num in res2)


n1, m1, n2, m2 = map(int, sys.argv[1:])
print(task1(n1, m1, n2, m2))