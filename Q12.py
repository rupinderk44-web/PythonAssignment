# 12. Write a program that inputs one string and outputs the alphabet that’s 
# used the most in the word, when an English word (might be mixed with upper 
# and lower cases) is given. Your output alphabet should be in uppercase. 
# If there are more than one alphabet that are used the most in the word, output ? [4 points] 

# Input: string with alphabet
# Output: string

def func(s):
  result = ''
  ####### add your code below #######
  s = s.upper()
  chars = []      
  count_of_chars = []     
  for char in s:
     if char not in chars:
      chars.append(char)
      count_of_chars.append(s.count(char))

  repeat_char = 0
  for count in count_of_chars:
    if count > repeat_char:
       repeat_char = count
   
  number_of_max_char = 0
  char_max_repeat = ""
  length_count = len(count_of_chars)
  for i in range(length_count):
     if count_of_chars[i] == repeat_char:
        number_of_max_char += 1
        char_max_repeat = chars[i]

  if number_of_max_char > 1:
    result = "?"
  else:
    result = char_max_repeat
  ####### add your code above #######
  return result

# test case 1
# Input: Mississippi
# Output: ?
print(func('Mississippi'))

# test case 2
# Input: zZa
# Output: Z
print(func('zZa'))