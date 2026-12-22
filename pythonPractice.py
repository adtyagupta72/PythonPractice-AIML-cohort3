# print("Hello World");

# wkjdvbhjkwdvhb owjhvdb ih

# print("How are you?");  print("Hi")
# print("Line test");      print("No this will not work")

'''This line is going to print a message how are you
and it is going to be a question for the user
asking how is he?
2eofbn 0
efo ih
2o fih

function abc()
    hello

'''

# { }

# print("This is demo of print", end="***")
# print("\n \tThis", "is", "demo", "of", "print", sep=" ")

# print("House-" * 5)
# print("*"*20)

# # 2 = 3
# # A litral's value can never be changed ever!
# # True = False

# myscore = 10        ######
# myScore = 10        #Camel Case
# my_score = 10       #Snake case

# _ = 10
# print(_)

# age = 10
# print("Age: ", age)

# age = "Ten"
# print("Age: ", age)

# name = "Aditya"
# profession = "Software developer"
# experience = 10
# print("Hello, I am", name, ". I am a ", profession, " professionally. And I have around ", experience, " years experience with it!")
# x = 5
# print("x: ", x)
# print(type(x))
# x = "Hello World"
# print("x: ", x)
# print(type(x))
# x = 20.5
# print("x: ", x)
# print(type(x))
# x = 1j
# print("x: ", x)
# print(type(x))
# x = ["apple", "banana", "cherry"]
# print("x: ", x)
# print(type(x))
# x = ("apple", "banana", "cherry")
# print("x: ", x)
# print(type(x))
# x = range(6)
# print("x: ", x)
# print(type(x))
# x = {"name" : "John", "age" : 36}
# print("x: ", x)
# print(type(x))
# x = {"apple", "banana", "cherry"}
# print("x: ", x)
# print(type(x))
# x = frozenset({"apple", "banana", "cherry"})
# print("x: ", x)
# print(type(x))
# x = True
# print("x: ", x)
# print(type(x))
# x = b"Hello"
# print("x: ", x)
# print(type(x))
# x = bytearray(5)
# print("x: ", x)
# print(type(x))
# x = memoryview(bytes(5))
# print("x: ", x)
# print(type(x))
# x = None
# print("x: ", x)
# print(type(x))

# x = 10
# y = 18

# z = x + y
# print(z)
# print(x + y)

# z = x - y
# print(z)
# print(x - y)

# z = y - x
# print(z)
# print(y - x)

# z = x * y
# print(z)
# print(x * y)

# z = x / y
# print(z)
# print(x / y)

# z = y / x
# # print(z)
# print(y / x)
# print(y // x)

# 10.49    - 10
# 10.55    - 11
# 10.10    - 10
# 10.89    - 11

# print( 5 % 2 )      #1
# print(27 % 20)      #7

# print( 2 ** 2 )       #4
# print( 3 ** 5 )


# print(1 + 3 - 5 / 7 * 3 * (2/3))
'''
1 + 3 - 5 / 7 * 3 * (2/3)
1 + 3 - 5 / 7 * 3 * 0.66
1 + 3 - 1.41372
1 + 1.59
2.59

1 + 3 - 5 / 7 * 2.001
1 + 3 - 5 / 14.007
1 + 3 - 0.35
'''

# x = 10
# print(x)
# x += 2      # x = x + 2
# print(x)

# a = 10
# b = 15

# print("a == b: ",  a == b)
# print("a < b: ", a < b)
# print("a > b: ", a > b)

# print("a <= b: ",  a <= b )
# print("a >= b", a >= b )

'''
A           B              A and B
True        True            True
True        False           False
False       False           False
False       True            False

A           B              A or B
True        True            True
True        False           True
False       False           False
False       True            True

A           not A
True         False
False        True
'''
# a = 10
# b = 12
# c = 14
# print( a<b and b>c )
# print( a<b or b>c )

# print(a is 10)
# print(a is 12)

# print(a is not 10)
# print(a is not 12)

'''

2 - 0000 0010
A       B       A & B
1       1         1
1       0         0
0       0         0
0       1         0
            
A       B       A | B
1       1         1
1       0         1
0       0         0
0       1         1

A   ~A
1    0
0    1

A       B       A ^ B
1       1         0
1       0         1
0       1         1
0       0         0

<< - Left shift operator
>> - Right shift operator

55 - 110111
55 << 1 => (110111 <- 101110)
1 5 0 4 1 3 1 2 1 1 0 0
32 + 0 + 8 + 4 + 2 + 0 = 46

55 >> 1 (110111 -> 011011) 1 + 2 + 8 + 16 => 27

55 << 2 (110111 <- 011100)

110111
'''

# name = input("Please enter your name: ")
# print("Hello ", name)

# x = int(input("Enter first value for sum: "))
# y = int(input("Enter second value for sum: "))
# z = x + y
# print("Sum: ",z)

# x = input("Enter first value for sum: ")
# y = input("Enter second value for sum: ")
# z = int(x) + int(y)
# print("Sum: ",z)

# input function always returns a string

# print("2 == 2: ", 2 == 2)
# print("2 == 2.: ", 2 == 2.)
# print("2 == 2.5: ", 2 == 2.5)
# print('abc' == 'abc')
# abc = 2
# print("abc" == abc)
# print(2 == abc)
# print(1 == abc)
# abc = 0
# print(1 == abc)
'''
if the_weather_is_good:
    go_for_a_walk()
    have_fun()
else:
    go_to_a_theater()
    enjoy_the_movie()
    have_lunch()

if the_weather_is_good:
    if nice_restaurant_is_found:
        have_lunch()
    else:
        eat_a_sandwich()
else:
    if tickets_are_available:
        go_to_the_theater()
    else:
        go_shopping()

  '''

# age = 17
# if age >= 18:
#     print("Eligible")

# largest_number = -999999999
# number = int(input())
# if number == -1:
#     print(largest_number)
#     exit()
# if number > largest_number:
#     largest_number = number

# while True:
#     print("I'm stuck inside a loop.")

# num = 1
# while num <= 5:
#     print(num)
#     num += 1 # num = num + 1

# Write a program to print even numbers from 2 to 10 using a while loop.
# num = 2
# while num <= 10:
#     if num % 2 == 0:
#         print(num)
#     num += 1

# num = 2
# while num <= 10:
#     print(num)
#     num += 2

# Write a program to print odd numbers from 1 to 9 using a while loop.

# Write a program to print numbers from 10 down to 1.

# Write a program to calculate the sum of numbers from 1 to 10 using a while loop.

# Write a program to print the multiplication table of 5 using a while loop.

# num = 1
# while num <= 10:
#     print(num * 5)
#     num += 1
    
#Write a program to print numbers greater than 5 from 1 to 10 using a while loop.

# num = 1
# while num <= 10:
#     if num <= 5:
#         print(num)
#     num += 1

#Write a program to print numbers between 1 and 20 that are divisible by 3.

# num =1
# while num <=20:
#     if num % 3 == 0 :
#         print(num)
#     num +=1

# print(7 % 3) # 1
# print(5 % 3) # 2

# Write a program to find the factorial of 5 using a while loop.
'''
5 * 4 * 3 * 2 * 1
num = 5 | 4 | 3 | 2 | 1
sum = 1
sum = num * sum
'''
# num = 5
# sum = 1
# while num >=1:
#     sum *= num
#     num -= 1
# print(sum)
''' Dry run = running code without executing it
num(>=1)     sum     
5           1
4           5
3           20
2           60
1           120
0           120

Output: 120
'''

# num = 1
# while num <= 10:
#     print(num)
#     num+=1


# num = 10
# while num >= 1:
#     print(num)
#     num -=1

# num = 2
# if num == 3:
#     print("This is 3")
# else:
#     print("this is else")

# print("If else is done!")

#Write a program to reverse the number 76543 using a while loop.
# num = 76543
# res = 0
# while num > 0:
#     temp = num % 10
#     res = (res * 10) + temp
#     num //= 10
# print(res)

# for count in range(100):
#     pass
#     print(count)

# print(range(0, 100))

# for count in range(1, 6):
#     print(count)

# iterator
# (0, 5)
# (0, 6)
# (1, 5)
# (1, 6)

#Write a program to print even numbers from 2 to 10 using a for loop.

# for count in range(1, 11):
#     if count % 2 == 0:
#         print(count)
# Write a program to print odd numbers from 1 to 9 using a for loop.

# for count in range(1, 11):
#     if count % 2 == 1:
#         print(count)

# Write a program to print numbers from 10 down to 1 using a for loop.

# for count in range(10, -1, -2):
#     print(count)

#Write a program to calculate the sum of numbers from 1 to 10 using a for loop.

# sum = 0
# for count in range(1, 11):
#     sum += count
# print(sum)

#Write a program to print the multiplication table of 5 using a for loop.

# for count in range(1, 11):
#     print(f' 5 x {count} = {5 * count}')

# Write a program to print numbers from 1 to 20 that are divisible by 3.

#Write a program to find the factorial of 5 using a for loop.

# a = 10

# print(a == 10 and a > 9)

# if a == 10 and a > 9:
#     print("This will satisfy")

# num = 1
# print("Loop is starting now")
# print("----====-------====------")
# while num <= 10:
#     if num == 6:
#         break
#     else: 
#         print(num)
#     num += 1
# print("Loop is ended now")
# print("----====-------====------")

# num = 0
# print("Loop is starting now")
# print("----====-------====------")
# while num < 10:
#     num += 1
#     if num == 5:
#         continue
#     else: 
#         print(num)
# print("Loop is ended now")
# print("----====-------====------")

#Write a program to print numbers from 1 to 10 and stop when the number is divisible by 7.

#Write a program to print numbers from 1 to 10, skipping all even numbers.

# i = 0
# j = 1

# print( i and j )
# print( i & j )

# a = " "

# if a:
#     print("a = True")
# numbers = []
# numbers = [10, 20, 30, 40, 50]
# print(numbers)
# print(type(numbers))

# print(f'first element: {numbers[0]}')
# print(f'second element: {numbers[1]}')
# print(f'third element: {numbers[2]}')
# print(f'fourth element: {numbers[3]}')

# numbers[1] = 100
# print(f'second element: {numbers[1]}')
# print(numbers)

# numbers[0] = numbers[2]
# print(numbers)


'''
0x0011    0x0013  0x0015      0x0017      0x0019
[10,       20,      30,         40,         50]
 0   1   2   3   4

1, 2, 3, 4, 5

numbers[0] => 10    
    => numbers[0] => address of numbers + (index * size of elem)
                     0x0011 + (0 * 2) => 0x0011
numbers[1] => 20
    => numbers[0] => address of numbers + (index * size of elem)
                     0x0011 + (1 * 2) => 0x0013
'''

# print(len(numbers))

# myList = ["One", 2, 2.5, True, False, [1, 2, 3]]
# print(len(myList))
# print(myList)
# myList[0] = 1
# print(myList)
# print(type(myList))
# print(len(myList))

# del myList[0]
# print(len(myList))
# print(myList)

# print(myList[0])
# print(myList[3])

# del myList
# print(myList)
# print(myList[0])

# print(myList[-1])
# print(myList[-2])

#list = [5,4,3,2,1]
# print(list)
# print(f'Length of list: {len(list)}')
# list.append(6) 
# print(list)
# print(f'Length of list: {len(list)}')

# list.insert(1, 10)

# print(list)
# print(f'Length of list: {len(list)}')


# list = [5,4,3,2,1]

# for index in range(len(list)):
#     print("Element: ", list[index])

# for index in range(len(list)):
#     print(f'list[{index}] -> ', list[index])

# my_list = []

# for count in range(1, 11):
#     my_list.append(count)

# print(my_list)

# for index in range(len(my_list)):
#     my_list[index] = my_list[index] + 10

# print(my_list)

# a = 10
# b = 20

# 1 ---------
# b = a + b
# a = b - a
# b = b - a
# 2 ---------
# c = b
# b = a
# a = c
# 3 ---------
# b = a * b
# a = b // a
# b = b // a

# a, b = b, a

# print(a)
# print(b)

# list = [8, 10, 6, 2, 4]
# list = [2, 4, 8, 6, 10]

# count = 0
# swapped = True
# for index1 in range(len(list) - 1):
#     swapped = False
#     for index in range(len(list) - (index1 + 1)):
#         count += 1
#         if list[index] > list[index + 1]:
#             swapped = True
#             list[index], list[index + 1] = list[index + 1], list[index]
#     if swapped == False:
#         break

# print(list)
# print("Loop ran for: ", count, " times")

'''
1                       4
[8, 10, 6, 2, 4]
[8, 6, 10, 2, 4]
[8, 6, 2, 10, 4]
[8, 6, 2, 4, 10]

2                       4
[6, 8, 2, 4, 10]
[6, 2, 8, 4, 10]
[6, 2, 4, 8, 10]
[6, 2, 4, 8, 10]        X

3                       4
[2, 6, 4, 8, 10]
[2, 4, 6, 8, 10]
[2, 4, 6, 8, 10]        X
[2, 4, 6, 8, 10]        X

4                       4
[2, 4, 6, 8, 10]
[2, 4, 6, 8, 10]        X
[2, 4, 6, 8, 10]        X
[2, 4, 6, 8, 10]        X

'''
# swapped = True
# count = 0
# while swapped:
#     swapped = False
#     for index in range(len(list) - 1):
#         count += 1
#         if list[index] > list[index + 1]:
#             swapped = True
#             list[index], list[index + 1] = list[index + 1], list[index]
# print(count)

# list_1 = [1]
# list_2 = list_1
# list_1[0] = 2
# print(list_2)

# my_list = [10, 8, 6, 4, 2]
# new_list = my_list[1:4]
# print(new_list)

# new_list = my_list[0:]
# print(new_list)

# list = []
# for index in range(0, 500):
#     list.append(index+1)

# # 175-450
# myNewList = list[174: 450]
# print(myNewList)

# my_list = [10, 8, 6, 4, 2]
# my_list1 = my_list[:]
# print("21 in my_list: ", 21 in my_list)
# print("2 in my_list: ", 2 in my_list)

# print(my_list1)
# my_list1[2] = 18
# print("21 in my_list1: ", 21 in my_list1)
# print("2 in my_list1: ", 2 in my_list1)
# print("18 in my_list1: ", 18 in my_list1)

# row = []
# for i in range(8):
#     row.append("WHITE_PAWN")
# print(row)
# print(len(row))

# row = ["WHITE_PAWN1" for i in range(8)] # List comprehension
# print(row)
# print(len(row))

# squares = [x ** 2 for x in range(10)]
# print(squares)

# squares = [x ** 2 for x in range(1, 11)]
# print(squares)

# # twos = [2 ** i for i in range(8)]
# # print(twos)

# odds = [x for x in squares if x % 2 != 0]
# print(odds)

# for element in squares:
#     print(element)

# list = [1,2, 3, 4, 5]
# list1 = [6, 7, 8, 9, 10]
# list2 = list.extend(list1)
# print("list: ", list)
# print("list1: ", list1)
# print("list2: ", list2)

# list = [[1, 2, 3], [1, 2, 3]]
# list1 = [
#             [1, 2], 
#             [1, 2, 3], 
#             [1, 2, 3, 4]
#         ]
# list = [[1, 2, 3], [1, 2, 3]]
# list2 = [
#             [1, 2, 0, 0], 
#             [1, 2, 3, 0], 
#             [1, 2, 3, 4]
#         ]
# list2 => 3, 4
# list2[0][0] => 1
# list2[0][1] => 2
# list[row][column]

# list2[0][0]
# A[0]

# list2[1][2]
'''
Student table
row ---
Column
|
|
roll number         Name        Address
11                  Abhishek    Bhopal
12                  Adtya       Indore
13                  Mayur       Silicon city
'''

# board = []
# for i in range(8):
#     row = ["EMPTY" for i in range(8)]
#     board.append(row)

# # print(board)

# board[0][0] = "ROOKS"
# board[0][7] = "ROOKS"
# board[7][0] = "ROOKS"
# board[7][7] = "ROOKS"

# # print(board)

# board[0][1] = "KNIGHT"
# board[0][6] = "KNIGHT"
# board[7][1] = "KNIGHT"
# board[7][6] = "KNIGHT"

# print(board)


# temps = [[h for h in range(24)] for d in range(31)]
# temps[row][col]
# print(temps)

# sum = 0
# for i in range(len(temps)):
#     sum += temps[i][11]
# average = sum / len(temps)
# print("Average: ", average)

# greater = -999999999
# for row in range(len(temps)):
#     for col in range(24):
#         if greater < temps[row][col]:
#             greater = temps[row][col]
# print("greater: ", greater)
# print([1, 2, 3])

'''
[
    [0, 0, 0, 0, 0, 0, 0, ....24]
    [0, 0, 0, 0, 0, 0, 0, ....24]
    [0, 0, 0, 0, 0, 0, 0, ....24]
    [0, 0, 0, 0, 0, 0, 0, ....24]
]
[
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0], 
[0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0, 0.0]]
'''


# def message():
#     print("Enter a value: ")

# print("Starting now")
# message()
# print("Completed now")

# print("Enter a value: ")
# message()
# a = int(input())
# # print("Enter a value: ")
# message()
# b = int(input())
# # print("Enter a value: ")
# message()
# c = int(input())

# def greet(name):        #Parameterised function
#     print("Hello", name)

# name = input("Enter your name :")
# greet(name)     #Arugumented function invocation

# def greetWithDetails(firstName, rollNo):
#     print("Hello RollNumber", rollNo, " ", firstName)

# name = input("Enter your name :")
# Name = "wkvjb"
# roll = int(input("Enter your rollNumber :"))
# greetWithDetails(name, roll)
# greetWithDetails(roll, name)

# def message(number, what):
#     print("Enter", what, "number", number)

# def message(number, what, xyz):
#     print("Enter", what, "number", number)
    
# message("telephone", 11)
# message("price", 5)
# message("number", "number")

# message(number1 = 11, what = "telephone")
# message(number = 11, what = "telephone", xyz = "xyz")

# def adding(a, b, c):
#     print(a, "+", b, "+", c, "=", a + b + c)

# adding(1, 2, 3)
# adding(c = 1, b = 2, a = 3)
# adding(3, c = 1, b = 2)
# adding(a = 3, 1, c = 2)

# def happy_new_year(wishes = True):
#     print("Three...")
#     print("Two...")
#     print("One...")
#     if not wishes:
#         return
#     print("Happy New Year!")

# happy_new_year(False)

# def greet():
#     print(1)
#     print(2)
#     print(3)
#     return
#     print(4)

# greet()

# def sum(a, b):
#     return a + b

# result = sum(11, 32)
# print(result)

# def sum(a, b, c, d, e):
#     return [a + 5, b + 5, c + 5, d + 5, e + 5]

# result = sum(11, 32, 55, 90, 1)
# print(result[0])
# print(result[1])
# print(result[2])
# print(result[3])
# print(result[4])

# print(None + 2)
# value = None
# if value is None:
#     print("Sorry, you don't carry any value")
# print(type(None))
# print(type(value))

# def hello(check):
#     if check is True:
#         return

# result = hello(False)
# print(result)       #False

# result = hello(True)
# print(result)       #True
'''
hello(False) => 
    check -> False  => None

hello(True) =>
    check -> True   => None
'''

# def strange_function(n):
#     if(n % 2 == 0):
#         return True
# print(strange_function(2)) #=> True
# print(strange_function(1)) #=> None

# def strange_list_fun(n):
#     strange_list = []
#     for i in range(0, n):
#         strange_list.insert(0, i)
#     return strange_list
# print(strange_list_fun(5)) #=> 4 / 0, 1, 2, 3, 4 / 0 / [4, 3, 2, 1, 0]

'''
list = [1, 2, 3]
list.insert(0, 4) => 4, 1, 2, 3
[1, 2, 3] => [4, => 1, 2, 3]
'''

# def scope_test():
#     x = 123
# scope_test()
# # print(x)
# # Global Vs Local

# def my_function():
#     print("Do I know that variable?", var)
# var = 1
# my_function()
# print(var)

# var = 2
# def mult_by_var(x):
#     return x * var
# print(mult_by_var(7))

# var = 7
# def mult(x):
#     var = 5     # Shadow variable of the global var variable
#     return x * var
# print(mult(7))


# def my_function():
#     var = 2
#     print("Do I know that variable?", var)
# var = 1
# my_function()
# print(var)

# def my_function():
#     global var
#     var = 2
#     print("Do I know that variable?", var)

# var = 1
# my_function()
# print(var)

'''
var     2       1
'''

# var = 2
# print(var)
# def return_var():
#     global var
#     var = 5
#     return var
# print(return_var())
# print(var)

# def my_function(n):
#     print("I got", n)
#     n += 1
#     print("I have", n)
# var = 1
# my_function(var)
# print(var)

# def my_function(my_list_1):
#     print("Print #1:", my_list_1)
#     print("Print #2:", my_list_2)
#     my_list_1 = [0, 1]
#     print("Print #3:", my_list_1)
#     print("Print #4:", my_list_2)
# my_list_2 = [2, 3]
# my_function(my_list_2)
# print("Print #5:", my_list_2)

# def my_function(my_list_1):
#     print("Print #1:", my_list_1)   #Copy of 2
#     print("Print #2:", my_list_2)
#     #my_list_1 = [0, 1]    # New list created locally
#     my_list_1.append(5)
#     print("Print #3:", my_list_1)
#     print("Print #4:", my_list_2)
#     del my_list_1[0]
#     print("Print #5:", my_list_1)
#     print("Print #6:", my_list_2)

# my_list_2 = [2, 3]
# my_function(my_list_2)
# print("Print #7:", my_list_2)

'''
Print #1:   [2, 3]      
Print #2:   [2, 3]
Print #3:   [3]         [2, 3]
Print #4:   [2, 3]
Print #5:   [2, 3]

'''

# tuple_1 = (1, 2, 4, 8)
# print("tuple_1: ", tuple_1)
# print("Type of tuple_1: ", type(tuple_1))
# tuple_2 = 1., .5, .25, .125
# print("tuple_2: ", tuple_2)
# print("Type of tuple_2: ", type(tuple_2))
# tuple_3 = 1, 2, 3, 4, 5
# print("tuple_3: ", tuple_3)
# print("Type of tuple_3: ", type(tuple_3))

# tuple_4 = ()
# print("tuple_4: ", tuple_4)
# print("Type of tuple_4: ", type(tuple_4))
# tuple_5 = 1,
# print("tuple_5: ", tuple_5)
# print("Type of tuple_5: ", type(tuple_5))
# tuple_6 = "hello",
# print("tuple_6: ", tuple_6)
# print("Type of tuple_6: ", type(tuple_6))

# my_tuple = (1, 10, 100, 1000)
# my_tuple.append(10000)
# del my_tuple[0]
# my_tuple[1] = -10
# print(my_tuple[0])
# print(my_tuple[1])
# print(my_tuple[2])
# print("Length of Tuple is: ", len(my_tuple))

# my_tuple1 = (10000, 100000)
# my_tuple2 = my_tuple + my_tuple1
# print(my_tuple2)
# print("Length of my_tuple2: ", len(my_tuple2))

# my_tuple2 => 12
# my_tuple2 = my_tuple2 + (12,)
# print(my_tuple2)
# print("Length of my_tuple2: ", len(my_tuple2))

# my_tuple2[0] = (13,)

# list = [1, 2]
# print(list * 5)

# my_tuple = (1, 10, 100, 1000)
# print(my_tuple * 3)

# check = 100 in my_tuple
# print(check)

# check = 200 in my_tuple
# print(check)

# check = 100 not in my_tuple
# print(check)

# check = 200 not in my_tuple
# print(check)

# list = [1, 2, 3, 4, 5]

# for index in range(0, len(list)):
#     print(list[index])
# print("-------------------")
# for elem in list:
#     print(elem)
# print("-------------------")
# tuple = (1, 2, 3, 4, 5)
# print("-------------------")
# for index in range(0, len(tuple)):
#     print(tuple[index])
# print("-------------------")
# for elem in tuple:
#     print(elem)

# my_tuple = tuple((1, 2, "string"))
# print(my_tuple)
# my_list = [2, 4, 6]
# print(my_list)
# print(type(my_list))
# tup = tuple(my_list)
# print(tup)
# print(type(tup))

# var = 123

# t1 = (1, )

# t2 = (2, )

# t3 = (3, var)

# t1, t2, t3 = t2, t3, t1

# print(t1, t2, t3)

# 1, 2, 3, 123
# 2, 3, 123, 1

# dict = { 
#     "a": "AA",
#     "a": "A",
#     "b": "B"
# }

# print(dict)
# print(len(dict))
# print(type(dict))

# phone_numbers = {
#     'boss': 5551234567, 
#     'Suzy': 22657854310
# }

# empty_dictionary = {}

# print(phone_numbers['boss'])
# print(phone_numbers['Suzy'])
# # print(phone_numbers['Suzy12'])

# dictionary = {
#                 "cat": "chat", 
#                 "dog": "chien", 
#                 "horse": "cheval"
#             }
# words = dictionary.keys()

# # words = ['cat', 'lion', 'horse', "dog"]
# for word in words:
#     if word in dictionary:
#         print(word, "->", dictionary[word])
#     else:
#         print(word, "is not in dictionary")

# print(words)
# print(dictionary.keys())


'''
1, 2, fiz, 4, buz, fiz, 7, 8, fiz, buz, 11, fiz, 13, 14, fizbuz, 16......50
'''

# for elem in range(1, 51):
#     if elem % 5 == 0 and elem % 3 == 0:
#         print("FizBuz")
#     elif elem % 5 ==0:
#         print("Buz")
#     elif elem % 3 ==0:
#         print("Fiz")
#     else:
#         print(elem)

# for elem in range(1, 51):
#     if elem % 3 == 0:
#         print("Fiz", end="")
#     if elem % 5 ==0:
#         print("Buz")
#     if elem % 3 != 0 and elem % 5 != 0:
#         print("\n", elem)

# Brut force => Efficiency

# dictionary = {
#                 "cat": "chat", 
#                 "dog": "chien", 
#                 "horse": "cheval"
#             }
# # print(dictionary.items())
# '''
# item => ("cat", "chat")
# item => ("dog", "chien")
# item => ("horse", "cheval")
# '''
# for item in dictionary.items():
#     # print(item)
#     print(item[0], ":", item[1])
# print("-------")
# print(dictionary.values())
# print("-------")
# for value in dictionary.values():
#     print(value)

# dictionary = {
#                 "cat": "chat", 
#                 "dog": "chien", 
#                 "horse": "cheval"
#             }

# dictionary1 = dictionary
# print("dictionary: ", dictionary)
# print("dictionary1: ", dictionary1)
# print("----------")
# dictionary["cat"] = "CAT"

# print("dictionary: ", dictionary)
# print("dictionary1: ", dictionary1)

# dictionary1 = dictionary.copy()
# dictionary["cat"] = "CATTTT"

# print("dictionary: ", dictionary)
# print("dictionary1: ", dictionary1)

# dictionary = {
#                 "cat": "chat", 
#                 "dog": "chien", 
#                 "horse": "cheval"
#             }

# dictionary["cat"] = "123"
# print(dictionary)
# dictionary["parrot"] = "456"
# print(dictionary)
# del dictionary["cat"], dictionary["dog"]
# print(dictionary)

# pol_eng_dictionary = {"kwiat": "flower"}
# pol_eng_dictionary.update({"gleba": "soil"})
# print(pol_eng_dictionary)
# pol_eng_dictionary.popitem()
# print(pol_eng_dictionary)

# pol_eng_dictionary = {
#     "zamek": "castle",
#     "woda": "water",
#     "gleba": "soil"
#     }

# for key, value in pol_eng_dictionary.items():
#     print("Pol/Eng ->", key, ":", value)

# if "castle".lower() in pol_eng_dictionary:
#    print("Yes")
# else:
#    print("No")

# pol_eng_dictionary.clear()
# print(pol_eng_dictionary)

'''
You need a program to evaluate the students' average scores;
-------The program should ask for the student's name, followed by her/his single score;-------
The names may be entered in any order;
-------Entering an empty name finishes the inputting of the data -------
A list of all names, together with the evaluated average score, should be then emitted.

Need: Average Score

Input: Name, Marks => Stops if blank name is received

    Adtya 70
    Ankit 89
    Abhishek 90
    Mayur 79
    Ankit 88
    Abhishek 77
    Adtya 89
    Abhishek 79

    Under the hood -> Data Storage
    Adtya 70, 89
    Ankit 89, 88
    Abhishek 90, 77, 79
    Mayur 79

    {
        "Adtya": (70, 89)
        "Ankit": (89, 88)
        "Abhishek": (90, 77, 79)
        "Mayur": (79,)
    }

Output:
Adtya: 44.5
Ankit: 78
Abhishek: 67
Mayur: 79

Program---------------------------

name = input("Enter name")
marks = float(input("Enter Marks"))
a = {}

myTupple = 12,

while -> name
    a[name] += marks,
    name = input("Enter name")
    marks = float(input("Enter Marks"))

for key, values in studentMarks.items():
    for elem in values:         values=> (70, 89), elem => 70
        sum += elem
        avg = sum/len(values)
'''

# name = input("Enter name (press enter to exit): ")
# marks = float(input("Enter Marks: "))
# studentMarks = {}

# while name:
#     if name in studentMarks:
#         studentMarks[name] += (marks,)
#     else:
#         studentMarks.update({name: tuple((marks,))})
#     name = input("Enter name (press enter to exit): ")
#     if name:
#         marks = input("Enter Marks: ")
#         if marks:
#             marks = float(marks)

# print(studentMarks)

# for name, marks in studentMarks.items():
#     print(name, ":", sum(marks)/len(marks))

# while True:
#     print("I'm stuck inside a loop.")

# name = input("Enter you name: ")
# print("Hey ", name)

# age = int(input("Enter your Age: "))
# print("You are ", age, "Years old")
# print(type(age))
# if type(age) == str:
#     print("You will live ", (85 - int(age)), "Years more!")

# value = int(input('Enter a natural number: '))
# print('The reciprocal of', value, 'is', 1/value)

# try:
#     value = int(input('Enter a natural number: '))
#     print('The reciprocal of', value, 'is', 1/value)        
# except:
#     print('I do not know what to do.')

# try:
#     value = int(input('Enter a natural number: '))
#     print('The reciprocal of', value, 'is', 1/value)        
# except ValueError:
#     print('I do not know what to do.')    
# except ZeroDivisionError:
#     print('Division by zero is not allowed in our Universe.') 
# except:
#     print("I am not prepared for this")
# try:
#     short_list = [1]
#     one_value = short_list[0.5]
# except TypeError:
#     print("Type Error is caught")

# try:
#     short_list = [1]
#     short_list.append(2)
#     short_list.depend(3)
# except AttributeError:
#     print("Error caught")

# temperature = input('Enter current temperature:')
# # print(type(float(temperature)))
# try:
#     temperature = float(temperature)
#     if isinstance(temperature, float):
#         if temperature > 0:
#             print("Above zero")
#         elif temperature < 0:
#             print("Below zero")
#         else:
#             print("Zero")
#     else:
#         print("Only float values are allowed!")
# except:
#     print("Only float values are allowed!")



# temperature = float(input('Enter current temperature:'))
# if temperature > 0:
#     print("Above zero")
# elif temperature < 0:
#     prin("Below zero")
# else:
#     print("Zero")

'''
P1: I am thinking about a number between 1-100, can you Guess it?
P2: 33
P1: To low, try again...
P2: 55
P1: To low, try again...
P2: 77
P1: To high, try again...
P2: 64
P1: To low, try again...
P2: 65
P1: Correct! You guessed it in 5 attempts!

random - for generating random number between 1-100
while loop  - infinite
    accept the input for guess
    conditions check
        - ==            Correct     break
        - <             Too low
        - >             Too High
'''

# import random
# secret = random.randint(1, 100)
# print("I am thinking about a number between 1-100, can you Guess it?")
# attempts = 0
# print("1")
# while True:
#     text = input("Enter your guess: ")
#     if text.isdigit():
#         guess = int(text)
#     else:
#         print("Please enter a whole number between 1-100!")
#         continue
#     print("2")
#     # guess = int(input("Enter your guess: "))
#     print("3")
#     attempts += 1
#     print("4")
#     if guess == secret:
#         print(f"Correct! You guessed it in {attempts} attempts!")
#         print("5")
#         break
#     elif guess < secret:
#         print("Too Low! Try again....")
#         print("6")
#     else:
#         print("Too High! Try again....")
#         print("7")
'''
School Management
    class management
        Class creation + Add Class Teacher
        Add students
        Mark attendance
        Scoring
        Ranker list preparation
        Fees management

Library management

Memory game
'''

# emojiList = ["🐧"]
# print(emojiList)

'''
Number guessing game
GST and bill calculator
3 - School Management
Electricity bill slab calculator
Quiz app
Expense tracker (CLI)
2 - Library management system
1 - Bank account simulator
Password strength checker and generator
To-do list with priorities and deadlines
4 - Railway ticket booking system
Text file analyser
'''

# try:
#     num = 10 / 5
#     if num == 2:
#         raise AttributeError
# except AttributeError:
#     print("Attribute Error is raised!")
# except:
#     print("Exception raised!")
# else:
#     print("This is else")
# finally:
#     print("This is finally")
'''
0.0 - 1.0 => 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9535768927411208

1 - 100
0.9535768927411208 => * 100 => 95
0.01 * 100 => 1
'''

# from random import random

# for count in range(5):
#     print(random())

# for count in range(5):
#     print(random() * 100)

# from random import random, seed
# seed(1)
# for i in range(5):
#     print(random() * 100)

# from random import randrange, randint
# print(randrange(11), end=' ')   # 11 is excluded
# print(randrange(0, 11), end=' ')    # 11 is excluded
# print(randrange(0, 11, 2), end=' ')   # 11 is excluded
# print(randint(0, 11)) # 11 is inclusive

# 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11
# 0, 2, 4, 6, 8, 10
# 1, 3, 5, 7, 9, 11

# for count in range(10):
#     print(count)

# print(range(10))


# from random import randint
# for i in range(10):
#     print(randint(1, 10), end=',')

# from random import choice, sample, seed
# my_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# # seed(0)
# print(choice(my_list))
# print(sample(my_list, 5))
# print(sample(my_list, 10))

# from platform import platform, machine, processor, system, version
# print(platform())
# print(platform(1))
# print(platform(0, 1))
# print(machine())
# print(processor())
# print(system())
# print(version())

# from platform import python_implementation, python_version_tuple
# print(python_implementation())
# print(python_version_tuple())

# for atr in python_version_tuple():
#     print(atr, end="")
#     print(".", end="")

'''
Camel Casing

Variable - name         myFullName  => myfullname  X 
Function - name()       myFullName()  => myfullname X
Class - Name            MyFullName
Object - nameObj        myFullNameObj

Snake Casing

Variable - name         my_full_name
Function - name()       my_full_name()  => myfullname X
Class - Name            My_Full_Name
Object - nameObj        my_full_name_obj

'''

# class MyFirstClass:
#     pass

# myFirstClassObj = MyFirstClass()        #=> default constructor
'''
() calls the constructor of the class
MyFirstClass - tells, which data type's object should be created
MyFirstClass() - collectovely creates a object and stores on a mememory address
= The memory address is given to the variable on left using assignment operator
myFirstClassObj is the variable sotring the object location, so this can be called as an object now. 
'''
# print("myFirstClassObj: ", myFirstClassObj)
# print("type(myFirstClassObj): ", type(myFirstClassObj))

# stack = []
# def push(val):
#     stack.append(val)
# def pop():
#     val = stack[-1]
#     del stack[-1]
#     return val
# push(3)
# print(stack)
# push(2)
# print(stack)
# push(1)
# print(stack)
# print(pop())
# print(stack)
# print(pop())
# print(stack)
# print(pop())
# print(stack)

# class Stack:
#     def __init__(self, A):  #self points to current instance
#         print("This is constructor from Stack!")
#         self.a = A

# print("--------------")
# stackObj = Stack() # implecitly current instance is sent in first param
# print(stackObj)
# print(stackObj.a)
# stackObj1 = Stack(20)
# print(stackObj1)
# print(stackObj1.a)
# stackObj2 = Stack(30)
# print(stackObj2)
# print(stackObj2.a)
# stackObj3 = Stack(40)
# print(stackObj3)
# print(stackObj3.a)
# stackObj4 = Stack(50)
# print(stackObj4)
# print(stackObj4.a)
# stackObj5 = Stack(60)
# print(stackObj5)
# print(stackObj5.a)
# stackObj6 = Stack(70)
# print(stackObj6)
# print(stackObj6.a)
# print("--------------")
# [ 10, 20, 30 ]
# class Stack:
#     def __init__(self):
#         print("This is constructor from Stack!")
#         self.stack_list = []

#     def push(self, item):
#         self.stack_list.append(item)

#     def pop(self):
#         deleted = self.stack_list[-1]
#         del self.stack_list[-1]
#         return deleted

#     def print(self):
#         print(f"Stack: {self.stack_list} Length: {len(self.stack_list)}")

# stack = Stack()
# stack.print()

# stack.push(10)
# stack.push(20)
# stack.push(30)
# stack.print()

# val = stack.pop()
# stack.print()

# stack1 = Stack()
# stack1.push(stack.pop())
# stack1.print()
# stack.print()

# class AddingStack(Stack):
#     def __init__(self):
#         super().__init__()
#         self.__sum = 0  #instance variable

#     def getSum(self):
#         return self.__sum

#     def push(self, item):
#         self.__sum += item
#         super().push(item)
    
#     def pop(self):
#         item = self.stack_list[-1]
#         self.__sum -= item
#         return super().pop()

# newAddingStackObj = AddingStack()
# newAddingStackObj.push(100)
# newAddingStackObj.push(200)
# newAddingStackObj.push(300)
# newAddingStackObj.print()
# print(newAddingStackObj.getSum())
# newAddingStackObj.pop()
# newAddingStackObj.print()
# print(newAddingStackObj.getSum())

# newAddingStackObj.a = 20    #instance variable
# newAddingStackObj.b = 30    #instance variable

# print(f"newAddingStackObj.a: {newAddingStackObj.a}")
# # del newAddingStackObj.a
# # print(f"newAddingStackObj.a: {newAddingStackObj.a}")

# newAddingStackObj.a = 40
# print(f"newAddingStackObj.a: {newAddingStackObj.a}")
# print("-------------")
# print("obj.__dict__: ", newAddingStackObj.__dict__)

# newAddingStackObj1 = AddingStack()

# class Student:
#     __count = 0       #Class variable
#     def __init__(self, name, age):
#         if name == "":
#             # print("name is required")
#             name = "EmptyName"
#         Student.__count += 1
#         self.name = name
#         self.age = age

#     def print(self):
#         print(f"Name: {self.name}, Age: {self.age}")

# ankit = Student("Ankit", 20)

# print(ankit.__dict__)
# print(f"Students created: {ankit._Student__count}")

# abhishek = Student("Abhishek", 21)
# abhishek.name = "Abhishek"
# abhishek.age = 21

# print(abhishek.__dict__)
# print(f"Students created: {abhishek._Student__count}")
# print(Student.__dict__)
# try:
#     mayur = Student()
#     print(mayur.__dict__)
# except:
#     print("The mayur object is not created yet!")


# print("Is name exsiting in Ankit object", hasattr(ankit, "name"))
# print("Is name exsiting in abhishek object", hasattr(abhishek, "name"))

# print("Is abc exsiting in Ankit object", hasattr(ankit, "abc"))

# if hasattr(ankit, "name"):
#     print("Name: ", ankit.name)
# else:
#     print("Name does not exist for Ankit!")


# if hasattr(ankit, "abc"):
#     print("abc: ", ankit.abc)
# else:
#     print("abc does not exist for Ankit!")

# class MyClass:
#     test = "This is a Test!"
#     def __init__(self):
#         self.a = 0          # Instance Variable

#     def method(self, b = 5):
#         print("Method is executed for a:", self.a)
#         self.b = b          # Instance Variable
#         print("b:", self.b)
#         self.a = self.a + self.b
#         print("a:", self.a)
#         self.second_method()

#     def second_method(self):
#         print("From second method!")

#     def visible(self):
#         print("Visible!")

#     def __hidden(self):
#         print("Hidden")

# obj = MyClass()
# obj.a = 10
# # print(obj.__name__)
# print(MyClass.__name__)     #built-in Variable in class
# print(type(obj).__name__)

# print(obj.__module__)
# print(MyClass.__module__)
# #obj.method(1)
#obj.method()

#obj.visible()
# try:
#     obj.__hidden()
# except:
#     print("Failed to call hidden method")
# finally:
#     obj._MyClass__hidden()      # Name Mangling

# print(obj.__dict__)     # Built-in Attribute
# print(MyClass.__dict__)



# obj.c = 30          # Instance Variable
# print(obj.c)

# obj1 = MyClass()
# obj1.a = 100
# obj1.method(2)


# class SuperOne:
#     pass

# class SuperTwo:
#     pass

# class Sub(SuperOne, SuperTwo):
#     pass

# print(SuperOne.__bases__)       # object
# print(SuperTwo.__bases__)
# print(Sub.__bases__)


# def printBases(cls):
#     print('( ', end='')
#     for x in cls.__bases__:
#         print(x.__name__, end=' ')
#     print(')')

# printBases(SuperOne)
# printBases(SuperTwo)
# printBases(Sub)


# class MyClass: #define a very simple class...
#     pass
# obj = MyClass() #through 11: ... and fill it with some attributes;
# obj.a = 1
# obj.b = 2
# obj.i = 3
# obj.ireal = 3.5
# obj.integer = 4
# obj.z = 5
# def incIntsI(obj): #this is our function!
#     for name in obj.__dict__.keys():
#         if name.startswith('i'): 
#             val = getattr(obj, name)
#             if isinstance(val, int): 
#                 setattr(obj, name, val + 1) 

# print("Key of obj: ", obj.__dict__.keys())  
# print(obj.__dict__)
# incIntsI(obj)
# print(obj.__dict__)
'''
Write expressions to set the third bit of an integer using bitwise OR and to test it using AND
The third bit is the bit with value 4 (1 << 2). First test it with AND then set it with OR. Print Third bit was already set: <True/False> and then after setting third bit: <number>

n = 10 / 4 / 1019
Expected output: 
F, 14
T, 4
F, 1023

=========================
n = 10
was_set = bool(n & (1 << 2))
ne = n | (1 << 2)
print("Third bit was already set:", was_set)
print("After setting third bit: ", ne)

and 
& AND => Bitwise and operator
| OR => Bitwise or operator
n == 10 and n < 11

a   b   a&b
T   T   T
T   F   F
F   T   F
F   F   F   

'''

# def a():
#     global A
#     A = 10
#     pass

# def b(AP):
#     A
#     a()

# def c():
#     num+""
#     a()
#     b()

# c()

# num = 10

# class Star:
#     def __init__(self, name, galaxy):
#         self.name = name
#         self.galaxy = galaxy

#     def __str__(self):
#         return f"Name: {self.name}, Galaxy: {self.galaxy}"

# myStar = Star("Sun", "Milky Way")
# print(myStar)

# class Vehicle:
#     pass
# class LandVehicle(Vehicle):
#     pass
# class TrackedVehicle(LandVehicle):
#     pass
# for cls1 in [Vehicle, LandVehicle, TrackedVehicle]:
#     for cls2 in [Vehicle, LandVehicle, TrackedVehicle]:
#         print(issubclass(cls1, cls2), end="\t")
#     print()

# print("===============")

# my_vehicle = Vehicle()
# my_land_vehicle = LandVehicle()
# my_tracked_vehicle = TrackedVehicle()
# for obj in [my_vehicle, my_land_vehicle, my_tracked_vehicle]:
#     for cls in [Vehicle, LandVehicle, TrackedVehicle]:
#         print(isinstance(obj, cls), end="\t")
#     print()

'''
A -> B,E -> C,D

C <- A
D <- A
E <- A
B <- A

B <- C X
E <- C X
'''

# class SampleClass:
#     def __init__(self, val):
#         self.val = val

# object_1 = SampleClass(0)
# object_2 = SampleClass(2)

# object_3 = object_1

# object_3.val += 1

# print(object_1 is object_2)
# print(object_2 is object_3)
# print(object_3 is object_1)

# print(object_1.val, object_2.val, object_3.val)

# string_1 = "Mary had a little "
# string_2 = "Mary had a little lamb"
# string_1 += "lamb"
# print(string_1 == string_2, string_1 is string_2)


# class Vehicle:
#     def __init__(self):
#         self.type = ""
#         self.registration = ""

#     def __str__(self):
#         return f"Type: {self.type}, Registration: {self.registration}"

# class LandVehicle(Vehicle):
#     def __init__(self):
#         Vehicle.__init__(self)
#         self.wheelNumber = 0

#     def __str__(self):
#         return super().__str__()+f" Wheels: {self.wheelNumber}!"

# car = LandVehicle()
# car.type = "Road"
# car.registration = "XGI397397"
# car.wheelNumber = 4

# print(car)

# class Level1:
#     variable_1 = 100
#     def __init__(self):
#         self.var_1 = 101
#     def fun_1(self):
#         return 102

# class Level2(Level1):
#     variable_2 = 200
#     def __init__(self):
#         super().__init__()
#         self.var_2 = 201
#     def fun_2(self):
#         return 202

# class Level3(Level2):
#     variable_3 = 300
#     def __init__(self):
#         super().__init__()
#         self.var_3 = 301
#     def fun_3(self):
#         return 302

# obj = Level3()
# print(obj.variable_1, obj.var_1, obj.fun_1())  # 100 101 102
# print(obj.variable_2, obj.var_2, obj.fun_2())  # 200 201 202
# print(obj.variable_3, obj.var_3, obj.fun_3())  # 300 301 302

# class SuperA:
#     var_a = 10
#     def fun_a(self):
#         return 11

# class SuperB:
#     var_b = 20
#     def fun_b(self):
#         return 21

# class Sub(SuperA, SuperB):
#     pass
# obj = Sub()
# print(obj.var_a, obj.fun_a())  # Output: 10 11
# print(obj.var_b, obj.fun_b())  # Output: 20 21

# class Level1:
#     var = 100
#     def fun(self):
#         return 101
# class Level2(Level1):
#     var = 200        
#     def fun(self):   
#         return 201
# class Level3(Level2):
#     pass
# obj = Level3()
# print(obj.var, obj.fun())  

# class Left:
#     var = "L"
#     var_left = "LL"
#     def fun(self):
#         return "Left"
# class Right:
#     var = "R"           
#     var_right = "RR"
#     def fun(self):      
#         return "Right"
# class Sub(Right, Left):
#     pass
# obj = Sub()
# print(obj.var, obj.var_left, obj.var_right, obj.fun())

# class One:
#     def do_it(self):
#         print("do_it from One")

#     def doanything(self):
#         self.do_it()

# class Two(One):
#     def do_it(self):
#         print("do_it from Two")
# one = One()
# two = Two()
# one.doanything() 
# two.doanything()

# import time
# class Tracks:
#     def change_direction(self, left, on):
#         print("tracks: ", left, on)

# class Wheels:
#     def change_direction(self, left, on):
#         print("wheels: ", left, on)

# class Vehicle:
#     def __init__(self, controller):
#         self.controller = controller 
#     def turn(self, left):
#         self.controller.change_direction(left, True)
#         time.sleep(0.25)
#         self.controller.change_direction(left, False)
# wheeled = Vehicle(Wheels())
# tracked = Vehicle(Tracks())
# wheeled.turn(True)
# tracked.turn(False)

# from datetime import datetime

# currentDateTime = datetime.now()
# print(currentDateTime)
# currentDateTime = currentDateTime.strftime("%d-%m-%Y %H:%M:%S")
# print(currentDateTime)

# class Top:
#     def m_top(self):
#         print("top")
# class Middle(Top):
#     def m_middle(self):
#         print("middle")

# class Bottom(Top, Middle):  # Wrong order!
#     def m_bottom(self):
#         print("bottom")

# class Top:
#     def m_top(self):
#         print("top")

# class Middle_Left(Top):
#     def m_middle(self):
#         print("middle_left")

# class Middle_Right(Top):
#     def m_middle(self):
#         print("middle_right")

# class Bottom(Middle_Right, Middle_Left):
#     def m_bottom(self):
#         print("bottom") 
# object = Bottom()
# object.m_bottom()
# object.m_middle()
# object.m_top()

# class Top:
#     def m_top(self):
#         print("top")

# class Middle_Left(Top):
#     def m_middle(self):
#         print("middle_left")        

# class Middle_Right(Top):
#     def m_middle(self):
#         print("middle_right")  

# class Bottom(Middle_Left,Middle_Right):
#     def m_bottom(self):
#         print("bottom")        

# object = Bottom()
# object.m_bottom()
# object.m_middle()
# object.m_top()

# def reciprocal(n):
#     try:
#         n = 1 / n
#     except ZeroDivisionError:
#         print("Division failed")
#         n = None
#     else:
#         print("Everything went fine")
#     finally:
#         print("It's time to say goodbye")
#     return n
# print(reciprocal(2))
# print(reciprocal(0))

# try:
#     i = int("Hello!")
# except Exception as e:
#     print(e)
#     print(e.__str__())

# def print_exception_tree(thisclass, nest = 0):
#     if nest > 1:
#         print("   |" * (nest - 1), end="")
#     if nest > 0:
#         print("   +---", end="")
#     print(thisclass.__name__)
#     for subclass in thisclass.__subclasses__():
#         print_exception_tree(subclass, nest + 1)
# print_exception_tree(BaseException)

# def print_args(args):
#     lng = len(args)
#     if lng == 0:
#         print("-")
#     elif lng == 1:
#         print(args[0])
#     else:
#         print(str(args))
# try:
#     raise Exception
# except Exception as e:
#     print(e, e.__str__(), sep=' : ' ,end=' : ')
#     print_args(e.args)
# try:
#     raise Exception("my exception")
# except Exception as e:
#     print(e, e.__str__(), sep=' : ', end=' : ')
#     print_args(e.args)
# try:
#     raise Exception("my", "exception")
# except Exception as e:
#     print(e, e.__str__(), sep=' : ', end=' : ')
#     print_args(e.args)

# class MyZeroDivisionError(ZeroDivisionError):    
#     pass


# def do_the_division(mine):
#     if mine:
#         raise MyZeroDivisionError("some worse news")
#     else:        
#         raise ZeroDivisionError("some bad news")

# try:
#     do_the_division(0)
# except ZeroDivisionError:
#     print('Division by zero')
# except Exception:
#     print('Paretn Exception')

# try:
#     do_the_division(1)
# except MyZeroDivisionError:
#     print('My division by zero')
# except ZeroDivisionError:
#     print('Original division by zero')


class PizzaError(Exception):
    def __init__(self, pizza='unknown', message=''):
        Exception.__init__(self, message)
        self.pizza = pizza

class TooMuchCheeseError(PizzaError):
    def __init__(self, pizza='unknown', cheese='>100', message=''):
        PizzaError.__init__(self, pizza, message)
        self.cheese = cheese

def make_pizza(pizza, cheese):
    if pizza not in ['margherita', 'capricciosa', 'calzone']:
        raise PizzaError(pizza, "no such pizza on the menu")
    if cheese > 100:
        raise TooMuchCheeseError(pizza, cheese, "too much cheese")
    print("Pizza ready!")

for (pz, ch) in [('calzone', 0), ('margherita', 110), ('mafia', 20)]:
    try:
        make_pizza(pz, ch)
    except TooMuchCheeseError as tmce:
        print(tmce, ':', tmce.cheese)
    except PizzaError as pe:
        print(pe, ':', pe.pizza)