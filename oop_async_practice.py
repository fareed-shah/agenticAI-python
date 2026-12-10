#Q1. 

# class Person:

#     def __init__(self,name,age):
#         self.name = name
#         self.age  = age


# prs_1 = Person(name="fareed",age=20)
# print(prs_1.name)
# print(prs_1.age)


# #Q2. 


# class BankAccount:
#     def __init__(self,account_balance):
#         self.__balance = account_balance

#     @property
#     def balance(self):
#         return self.__balance

#     @balance.setter
#     def balance(self,set_amount):

#         if set_amount < 0:
#             print("can not input negative balance : ",set_amount)
#         else:
#             self.__balance = set_amount    


# b1 = BankAccount(7000)  
# print("Initial deposit : ",b1.balance)
# b1.balance = -3000


#Q3. 


# class Temperature:

#     def __init__(self,celsius):
#         self.__celsius = celsius


#     @property
#     def celsius_temp(self):
#         return self.__celsius


#     @celsius_temp.setter
#     def celsius_temp(self,value):

#         if value < -273.15:
#             print("invalid value")
#         else:
#             self.__celsius = value    


# c1 = Temperature(-300)
# print(c1.celsius_temp)
# c1.celsius_temp = -300


#Q4. 

# class MathHelper:


#     @staticmethod
#     def is_even(value):
        

#         if value % 2 == 0:
#             return True
#         else:
#             return False


# print(MathHelper.is_even(7))

#Q5. 

# class Student:

#     count = 0

#     def __init__(self):
#         Student.count += 1

#     @classmethod
#     def get_count(cls):
#         return cls.count
     

# std1 = Student()
# std2 = Student()


# print(std1.get_count())


#Q6. 

# class Animal:

#     def speak(self):
#         pass


# class Dog(Animal):

#     def speak(self):
#         print("Woof!")

# dog= Dog()
# dog.speak()        

#Q7. 

# class Cat:

#     def speak(self):
#         print("Meow")
     

# class Cow:

#     def speak(self):        
#         print("Moo")

# poly = [Cat(),Cow()]

# for i in poly:
#     i.speak()

#Q8. 

# from abc import ABC, abstractmethod

# class Shape(ABC):

#     @abstractmethod
#     def area(self):
#         pass


# class Rectangle(Shape):

#     def __init__(self,length,width):
#         self.lenght = length
#         self.width = width

#     def area(self):
#         return self.lenght * self.width

# Rec1 = Rectangle(10,15)    
# print(Rec1.area())

        
#Q9. 

# try:
#     num = float(input(" enter number :"))
#     result =  10 / num
    
# except ZeroDivisionError:
#     print(" can not divide by zero ")

# except ValueError:
#     print(" enter only numbers ")

# else:
#     print(num," / 10 : ",result)        
# finally:
#     print("Done")    


#Q10. 

# try:
#     n1 = int(input("  enter a  number : "))
# except ValueError:
#     print(" kind input nunbers only ")


#Q11. 

# import asyncio


# async def countdown():

#     for i in range(3, 0, -1):
#         print(i)
#         await asyncio.sleep(1)

#     print("Liftoff!")


# asyncio.run(countdown())

#Q12.

# import asyncio


# async def task_a():
#     await asyncio.sleep(1)
#     print("Task A completed")


# async def task_b():
#     await asyncio.sleep(1)
#     print("Task B completed")


# async def main():
#     await asyncio.gather(
#         task_a(),
#         task_b()
#     )


# asyncio.run(main())