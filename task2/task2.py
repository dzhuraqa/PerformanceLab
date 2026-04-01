import sys
import math


def points_to_ellipse(ellipse_file, points_file):
    with open(ellipse_file, 'r') as f:
        lines = f.readlines()
        x_c, y_c = map(float, lines[0].split())
        a, b = map(float, lines[1].split())

    with open(points_file, 'r') as f:
        for line in f:
            x, y = map(float, line.split())
            result = ((pow((x - x_c), 2) / pow(a, 2))) + ((pow((y - y_c), 2) / pow(b, 2)))
            if math.isclose(result, 1.0, rel_tol=1e-9):
                answer = 0
            elif result < 1:
                answer = 1
            else:
                answer = 2

            print(answer)


ellipse_file = sys.argv[1]
points_file = sys.argv[2]

points_to_ellipse(ellipse_file, points_file)