# 4. Write a program that outputs the number that has 
# the largest absolute value among the three numbers. [2 points]

# Input: number
# Output: number

def func(num1, num2, num3):
    result = 0
    ####### add your code below #######
    abs_num1 = abs(num1)
    abs_num2 = abs(num2)
    abs_num3 = abs(num3)

    if abs_num1 > abs_num2 and abs_num1 > abs_num3:
        result = num1
    elif abs_num2 > abs_num1 and abs_num2 > abs_num3:
        result = num2
    else:
        result = num3
    ####### add your code above #######
    return result

# test case 1
# Input: 55, -81, 39
# Output: -81
print(func(55, -81, 39))

# test case 2
# Input: 5, 5.5, 0
# Output: 5.5
print(func(5, 5.5, 0))