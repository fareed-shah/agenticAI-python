#Q1 , Q2 

# with open("sample.txt", "w") as file:
#     file.write("Hello! I am learning Python File Handling.")


# with open("sample.txt","r") as file:
#     print(file.read())

#Q3
# with open("sample.txt","a") as file:
#     file.write(" appended text : ")
#     file.close()
    
#Q4

# file = open("sample.txt","r+")
# read_content = file.read()
# print("Original content :" , read_content)
# file.seek(0,2)
# file.write(" (updated)")
# file.seek(0)
# updated_content = file.read()
# print("Updated Content:", updated_content)

# file.close()

#Q5

# file = open("test.txt", "w+")
# file.write("First line")
# file.seek(0)
# content = file.read()
# print(content)
# file.close()

#Q6

# file = open("test.txt", "a+")
# file.write("\nSecond line")
# file.seek(0)
# read_content = file.read()
# print(read_content)
# file.close()

#Q7

# import os
# os.remove("test.txt")
# print("File deleted")


#Q8

# import datetime

# today = datetime.datetime.now().strftime("%d-%m-%Y")
# print("Today's Date:", today)

# current_time = datetime.datetime.now()
# print("Current Time:", current_time)

#Q9

# import time

# time.sleep(2)
# print(time.asctime())

#Q10

# square = lambda x: x ** 2

# result = square(5)
# print(result)

#Q11

# numbers = [1, 2, 3, 4]

# squared = map(lambda x: x ** 2, numbers)
# print(list(squared))


#Q12

from functools import reduce
numbers = [1, 2, 3, 4, 5]
total = reduce(lambda x, y: x + y, numbers)

print(total)

names = ["Ali", "Ahmed", "Sara"]
marks = [85, 92, 78]

result = zip(names, marks)

print(list(result))