# 10. Here is a list about the scores(integers) of each student. 
# Using the statistics module, write a program that outputs the percentage of 
# the number of students whose scores are higher than the average of the class. 
# (Output should be three decimal places and % at the end.) [4 points] 

# Input: list with positive integers
# Output: string

import statistics as stat
def func(scores):
    result = ''
    ####### add your code below #######
    average_of_class = stat.mean(scores)
    student = 0
    for score in scores:
        if score > average_of_class:
            student += 1

    score_high_avg = student * 100 / len(scores)
    result = format(score_high_avg, ".3f") + "%"
    ####### add your code above #######
    return result

# test case 1
# Input: 50, 50, 70, 80, 100
# Output: 40.000%
print(func([50, 50, 70, 80, 100]))

# test case 2
# Input: 100, 95, 90, 80, 70, 60, 50
# Output: 57.143%
print(func([100, 95, 90, 80, 70, 60, 50]))






