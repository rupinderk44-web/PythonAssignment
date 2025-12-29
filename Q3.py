# 3. Write a program to calculate the perimeter of the triangle, 
# based on the three points given by user. [2 points]

# Input: tuple
# Output: number
import math
def func(a,b,c):
    result = 0
    ####### add your code below #######
    AB = math.sqrt((b[0] - a[0])**2 + (b[1] - a[1])**2)
    BC = math.sqrt((c[0] - b[0])**2 + (c[1] - b[1])**2)
    CA = math.sqrt((a[0] - c[0])**2 + (a[1] - c[1])**2)
    result  = round(AB + BC + CA)
    ####### add your code above #######
    return result

# test case 1
# Input: (5, 1), (5, 4), (1, 1)
# Output: 12
print(func((5, 1), (5, 4), (1, 1)))

# test case 2
# Input: (0, 0), (3, 0), (0, 4)
# Output: 12
print(func((0, 0), (3, 0), (0, 4)))
