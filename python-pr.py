# numbers = [1,2,3,4,-5,-6]
# positive_number_count = 0
# for num in numbers:
#     if num > 0:
#         # positive_number_count = positive_number_count + 1
#         positive_number_count += 1

# print(positive_number_count)



# n = int(input("Enter number N:- "))
# sum_even = 0

# for i in range(1,n+1):
#     if i%2 == 0:
#         sum_even+=1

# print(sum_even)

# fruit = ["apple","banana","cherry"]
# for x in fruit:
#     print(x)

# numbers = [1,2,3,4,-5,-6,-7]
# positive_number_count = 0
# for num in numbers:
#     if num > 0:
#         positive_number_count = positive_number_count + 1
#         # positive_number_count +=1

#         print("final count: ",positive_number_count)



# start = int(input("Enter the start = "))
# stop = int(input("Enter the stop = "))

# for i in range(start,stop):
#     print(i)


# num = int(input("Enter the Number: "))
# for i in range(1,11):
#     print(num,"X",i,"=",num*i)


# number = 29

# is_prime = True

# if number > 1:
#     for i in range(2,number):
#         if (number%i) == 0:
#             is_prime = False
#             break



# while loop
# a = 1
# while a <= 30:
#      a = a + 1 
#      print(a)
    

# a = int(input("enter your number")) 
# while a > 0:
#     print(a % 10)
#     a = a // 10





# now function
# def multiply(a,b):
#     print(a*b)
# multiply(12,12)

# def sum(a,b):
#     print(a+b)
# sum(12,12)

# def sub(a,b):
#     print(a-b)
# sub(12,12)

# def div(a,b):
#     print(a/b)
# div(12,12)
# this all are argument called positinal argument


# def introduce(name,age,city):
#         print(f"i am {name},and i am{age} old, and i belongs to {city}")
# aa code ma pane je agal vahre ane perametr ma agla pachl hoy to error ave che 
# introduce(name="ayan",age=19,city="wankaner")



# now list some advace concept
# l = [1223,2134,134,12,244444,444443]

# largest = l[0]
# index = 0


# for i in range(len(l)):
#      if l[i]>largest:
#           largest = l[i]
#           index = l

# print(f"in this list largest number is {largest} at index {index}")





# # यह हमारी लिस्ट है जिसमें हम सबसे बड़ा नंबर ढूँढेंगे।
# numbers =  [1223,2134,134,12,244444,444443]

# # हम शुरुआत में मान लेते हैं कि पहला नंबर ही सबसे बड़ा है।
# # 'largest_number' वेरिएबल में हम सबसे बड़ा नंबर स्टोर करेंगे।
# largest_number = numbers[0]  # यहाँ largest_number 10 है।

# # 'index_of_largest' वेरिएबल में हम सबसे बड़े नंबर का इंडेक्स स्टोर करेंगे।
# index_of_largest = 0         # यहाँ index_of_largest 0 है।

# # हम लिस्ट के हर नंबर को चेक करने के लिए एक 'for' लूप का इस्तेमाल करेंगे।
# # 'i' वेरिएबल हर बार लिस्ट के एक-एक नंबर को दर्शाता है।
# for i in range(len(numbers)):
#     # यहाँ हम हर नंबर की तुलना 'largest_number' से करते हैं।
#     # 'if' कंडीशन चेक करती है कि क्या वर्तमान नंबर, 'largest_number' से बड़ा है।
#     if numbers[i] > largest_number:
#         # अगर हाँ, तो हम 'largest_number' को नए बड़े नंबर से बदल देते हैं।
#         largest_number = numbers[i]
#         # और उसके इंडेक्स को भी अपडेट कर देते हैं।
#         index_of_largest = i

# # जब लूप खत्म हो जाता है, तो हमें सबसे बड़ा नंबर और उसका इंडेक्स मिल चुका होता है।
# # अब हम इन परिणामों को प्रिंट करते हैं।
# print(f"number: {largest_number}")     
# print(f"index: {index_of_largest}")






# tuple
# tuple is immutable - we can not change any value



# set 
# set declare with curly{} 
# set are mutable- we can change value 
# we can not put any duplicate value 
# set has methos to add and upadte value

     



# exception handling 
# in python there are so many error that we can not handle 
# synatx, indentation error 
# ana sivay ni baki na ne exception kahe che 

# exception is:: jiyare apde koi pan ne 10/0 or bija ava ketlak operation kari tiayre je 
# error ave che ene exception kahe che 
# now example below
# a = int(input("enter the number:- "))
# print(10/a)

# another example of exception that solve the all problem
# a = input("enter the number:- ")
# try:
#     print(10/a)
# except ZeroDivisionError:
#     print("sorry try another number")
#     print("zero note accept please try another number")
#     # aa problem mota code mate usefull che 
#     # then 
# print("ok you have done division")
  
# a = input("enter the number:- ")
# # વપરાશકર્તા પાસેથી ઇનપુટ હંમેશા string માં હોય છે.

# try:
#     # ઇનપુટને પહેલા integer માં બદલવાનો પ્રયાસ કરો.
#     num = int(a)
#     # ama int input e same j che 
#     # પછી જ ભાગાકાર કરો. આનાથી TypeError અટકાવી શકાય છે.
#     result = 10 / num
    
#     print(result)
#     print("ok you have done division")

# except ZeroDivisionError:
#     # જો num શૂન્ય હોય તો આ બ્લોક ચાલશે.
#     print("Sorry, try another number.")
#     print("Zero is not accepted. Please try another number.")
    
# except ValueError:
#     # જો વપરાશકર્તા કોઈ અંક સિવાયનું કંઈપણ દાખલ કરે (જેમ કે 'hello'), 
#     # તો int() માં બદલવાનો પ્રયાસ નિષ્ફળ જશે અને આ બ્લોક ચાલશે.
#     print("Invalid input! Please enter a valid number.")

# આ રીતે, જો કોઈ પણ ભૂલ થાય, તો 'except' બ્લોક ચાલશે અને 
# 'ok you have done division' લાઇન ફક્ત સફળ ભાગાકાર પછી જ પ્રિન્ટ થશે.
# aa exception handling no cide che 
# this is the most imp part 


# n = 10
# try:
#     res = n / 0
# except ZeroDivisionError:
#     print("Can't be divided by zero!")
#     # this is also code of Exception handling

# try:
#     n = 0
#     res = 100 / n
    
# except ZeroDivisionError:
#     print("You can't divide by zero!")
    
# except ValueError:
#     print("Enter a valid number!")
    
# else:
#     print("Result is", res)
    
# finally:
#     print("Execution complete.")

# age = int(input("enter your age:- "))
# if age < 10 or age >= 19:
#     raise ValueError("please enter right age or enter your age between 10 to 18")
# else:
#     print("you got the addmisson")

# print("if you got the addmisson in this school, your acadmic start will soon")














# file handling
# there are two type of file: .txt,.docx,.log etc..
# binary: .mp4,.mov,.png,.jpeg etc..
# in python we use this but we can only these operation

# Python thi apde file (text, CSV, JSON, etc.) read, write, update kari sakiye.
# Aa mainly 4 step ma divide thay:
# Open file
# Read/Write/Update
# Close file

# "r" → Read (default, file hovi j joye)
# "w" → Write (puranu overwrite kari nakhe)
# "a" → Append (last ma add kare, delete nathi karto)
# "x" → Create (navi file banave, already hoy to error aape)
# "b" → Binary mode (images, audio, etc. mate)
# "t" → Text mode (default)
# aa thodak mode che je file open mate kam ave che 


# f = open(r'C:\Users\admin\OneDrive\Desktop\python\py.txt')
# print(f.read())         # pura file read
# print(f.readline())     # ek line read
# print(f.readlines())    # badhi lines list ma
# f.close()

# a = open(r'C:\Users\admin\OneDrive\Desktop\python\py.txt')
# print(a.read())
# a.close()
# # print(c.readline())

# try:
#     with open(r'C:\Users\admin\OneDrive\Desktop\python\py.txt', 'r', encoding='utf-8') as a:
#         content = a.read()
#         print(content)
# except FileNotFoundError:
#     print("The file was not found. Please check the path.")
# except UnicodeDecodeError:
#     print("There was a problem reading the file. Try a different encoding.")



# p = open('python-pr.py')
# print(p.read())


# a = open("demo.txt","r")
# # print(a.read())
# line1 = a.readline()
# print(line1)

# line2 = a.readline()
# print(line2)
# # ama jiyare data na hoy to data print to thase apn empty
# a.close()


# a = open("number.py","r")
# w- e over write karva means ke tene saf karine tene upar lakhva nu 
#  a- data ne append kare che means ke ddata ne chele add kare che 
# a.write("my plan is become a good person and buisnessman\n")
# print(a.read())
# a.close()
# pachi e check karvu ke over write kari lidha pachi tene pachu kai rite levu e ek yadd rakhvu 


# with open("demo.txt","r") as f:
#     f.read()
#     # print(data)
# aa bey same code che tene variable store karvo jaruri che 

# with open("demo.txt","r") as f:
#     data = f.read()   # store in variable
#     print(data)
# aa code ma close() lakhvu jaruri nathi with e close lakhi nakhe che by default
# avi rite badha operation kari saki chi 

# import os 
# os.remove("dlee.txt")-- avi rite kuch ne delete kari saki chi module thi 

# with open("practice.txt","w") as f:
#     f.write("hi !!\n i am Mohamad Ayan\n")
#     f.write("My father is famer and grain treder")-- aa rite write karava mate file pan abanvi saki chi

# with open("practice.txt","r") as f:
#     data = f.read()

# new_data= data.replace("Mohamad","Mohammad")
# print(new_data)
# # done

# word = input("enter the word whatever you want:- ")
# with open("practice.txt","r") as f:
#     data = f.read()
#     if (data.find(word) != -1):
#     if(word in data)
#         print("done, found")
#     else:
#         print("not found, try another word")

# def check_forline():
#     word = "learning"
#     data = True
#     line_no = 1
    
#     with open("demo.txt","r") as f:
#         while data:
#             data = f.readline()
#             if word in data:
#                 print(line_no)
#                 return line_no  # line number return karse
#             line_no = line_no + 1

#     return -1   # if word not found
# advance code after debuge
# def check_forline():
#     word = "person and webdeveloper"
#     data = True
#     line_no = 1
    
#     with open("demo.txt","r") as f:
#         while data:
#             data = f.readline()
#             print("Checking line:", line_no, "->", data.strip())  # debug
#             if word in data:
#                 print("Found on line:", line_no)
#                 return line_no
#             line_no = line_no + 1

#     return -1

# check_forline()
# # fuction call is mandtory

def readfile(filename):
    try:
        with open(filename, "r")as f:
            print(f.read())
    except FileNotFoundError:
        print(f"file{filename} is not found, please check the file directory: ")

readfile("demo.txt")
readfile("1.txt")
readfile("2.txt")
readfile("py.txt.txt")






















# OOPs
# in fuction- redudancy down and rusability up
# class is blueprint for creating objects


# # basic code :
# class car:
#     def __init__(self, brand, name):
#         self.brand = brand
#         self.name = name
# # Object create karo
# c1 = car("toyota", "hilux")
# #Object properties print karo
# print(c1.brand, c1.name)



# create class:
# class Student:
#     name = "ayan"

# creating objects:(instance, or instance of class)
# s1= Student()
# print(s1.name)
# s2= Student()
# print(s1.name)

# class Car():
#     color = "black"
#     brand = "Mahindra"
#     car_name = "scorpio"

# car_1 = Car()
# print(car_1.color)
# print(car_1.car_name)

# constructor
# __init__-- aa function always excute thase , if we will worte or nor 
# class student:
#   def __init__(self,fullname):
#     self.name = fullname
#     print("adding data into student table")
# s1= student
# name = "ayan"
# print(name)

# s2 = student
# name ="riyan"
# print(name)

# s3 = student
# name = "khorajiya \nkhorajiya"
# print(name)



# class farm:
#   crop = "cotton"
#   type = "kapsiya varo"
#   seed = "suraxa"

# c1 = farm
# print("crop name is: ",c1.crop)

# c2 = farm
# print(f"here are the seed {c2.seed} and cotton type is {c2.type}: ")
# print("follow us to learn somthing about the farming")

# class farm:
#     def __init__(self, type, seed, crop):
#         self.type = type
#         self.seed = seed
#         self.crop = crop
#         print("this is the description about my farm")

# # Class na object banaavi ne variables set karo
# # c1 = farm("kapasiya varo", "suraxa", "cotton")
# c1 = farm
# type = "kapasiya varo"
# print(type)

# c2 = farm
# seed = "suraxa"
# print(seed)

# c3 = farm
# cotton = "cotton"
# print(cotton)

# class student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         total = 0
#         for i in self.marks:
#             total += i
#         avg = total / len(self.marks)
#         print(f"{self.name}'s average marks: {avg}")


# class student:
#     def __init__(self, name, marks):
#         self.name = name
#         self.marks = marks

#     def get_avg(self):
#         total = 0
#         for i in self.marks:
#             total += i
#         avg = total / len(self.marks)
#         print(f"{self.name}'s average marks: {avg}")


# # user input lo marks list ma
# name = input("Enter student name: ")
# m1 = int(input("Enter subject 1 marks: "))
# m2 = int(input("Enter subject 2 marks: "))
# m3 = int(input("Enter subject 3 marks: "))

# # student object banavo
# s1 = student(name, [m1, m2, m3])

# # average calculate karvo
# s1.get_avg()




# these are most 4 pillars of oops
# 1. absraction
# in shoer kevi rite vastu ne implement kare che e hide kare che, khali essential feature saw kare che 
# unneccrssory vastune chupavi le chee jeni user ne need nathi e 


# 2. encapsulation
# data and function ne single unit ma kare che ek ane te object che 
# in short data ni capsul banai nakhe che 


# 3. inheritance
# ek j calss ni andar bija class use kari saki chi teno use pan kari skai 
# che. (like car ni andar electric car) 
 

# 4. polymorphism
# ek object anek rup lai sake che and jemke car no sub part 
#  electric car che avi rite car e diffrent rite inherit pan 
# thay  che and fule type na pan thay che plymorphism


# class Account:
#     def __init__(self,bal,acc):
#         self.balance = bal
#         self.account_no = acc

#         # now some methods 
#         # debit method
#         def debit(self,amount):
#             self.balance =- amount
#             print("$RS.",amount,"debited")
#             print("total balance = ",self.get_balance())

#         # credit method
#         def debit(self,amount):
#             self.balance =+ amount
#             print("$RS.",amount,"credited")
#             print("total balance = ",self.get_balance())


#         def get_balance(self):
#             return self.balance

# bal1 = int(input("enter your balance:-"))  
# acc1= int(input("enter your acc no:- "))
# print(f"your balace is {bal1} and your account number is this-{acc1}" )


# class car:-- inheritence
#     def __init__(self, brand, name):
#         self.brand = brand
#         self.name = name

# class electricCar(car):
#     def __init__(self, brand, name,bettery_size):
#         # self.brand=brand
#         # self.name=name -- ani jagiyae niche nu lakhi saki
#         super().__init__(brand,name)
#         self.betterysize = bettery_size

# my_be6 = electricCar("mahindra","be6","50kWH")
# print(my_be6.betterysize)

# c1 = car("toyota", "hilux")
# print(c1.brand, c1.name)

# -- je vastu parivate thay jai che ene class ni bahar access nathi kari sakta # done 
# privet ne saw karvaa agal attribute ni agal (__.)muki devu  
# example
# class men:
#     __name = "ayan"
# p1 = men()
# print(p1.__name)   
# # have aa code nu explanation 
# Python ma __name (double underscore) → Private Attribute bani jai.
# Private attributes class ni bahar thi direct access na kari shakai.

# class Men:
#     name = "Ayan"   # Public
# p1 = Men() -- by default public 
# print(p1.name)   # ✅ Ayan


# class Men:
#     _age = 20   # Protected
# p1 = Men()
# print(p1._age)   # ✅ 20 (pan interview ma kahiye ke direct access na karvo joiye)


# class Men:
#     __secret = "hidden"   # Private

#     def get_secret(self):   # Public method to access
#         return self.__secret

# p1 = Men()
# # print(p1.__secret)   # ❌ Error
# print(p1.get_secret()) # ✅ hidden

# # Internal name mangling thi access:
# print(p1._Men__secret)   # ✅ hidden (not recommended in real coding)


# Public
# Default in Python.
# Accessible everywhere (inside + outside class).
# Example: self.name.

# Protected (_)
# Just a convention (not strict).
# Accessible outside but used only in subclasses.
# Example: self._age.

# Private (__)
# Not directly accessible outside.
# Python does Name Mangling (_ClassName__var).
# Must use getter/setter method for access.
# Example: self.__secret.

# Name Mangling
# Private attribute rename kari ne _ClassName__attribute bani jai.
# Example: obj._Men__secret.

# Encapsulation
# Private + getter/setter methods thi implement thay che.
# Interview ma mostly "Encapsulation in Python" puchay.


# # this is the final example 
# class Men:
#     __name = "Ayan"   # Private

#     def get_name(self):   # Getter method
#         return self.__name

#     def set_name(self, new_name):   # Setter method
#         self.__name = new_name

# p1 = Men()

# # Direct access ❌
# # print(p1.__name)

# # Access via getter ✅
# print(p1.get_name())   # Ayan

# # Change via setter
# p1.set_name("Mohammad Ayan")
# print(p1.get_name())   # Mohammad Ayan



# code 

# # Python OOP Complete Guide - Theory se Code tak

# # 1. BASIC CLASS AND OBJECT
# print("\n" + "="*50 + "\n")

# print("=== 1. CLASS AUR OBJECT ===")

# class Student:
#     # Class variable (sabke liye same)
#     col_name = "Marwadi university "
    
#     # Constructor - Object banate time automatically call hota hai
#     def __init__(self, name, age, grade):
#         # Instance variables (har object ke liye alag)
#         self.name = name
#         self.age = age
#         self.grade = grade
    
#     # Instance method
#     def introduce(self):
#         return f"Hi, my name is {self.name}, i am {self.age} year old ,i am study in {self.grade} at the marwadi university."
    
#     # Instance method
#     def study(self, subject):
#         return f"{self.name} study in diploma {subject}"

# # Objects banate hain
# student1 = Student("Mohammad Ayan", 19, "Diploma CSE")
# student2 = Student("Riyan", 19, "Diploma civil")

# print(student1.introduce())
# print(student2.study("Diploma civil"))
# print(f"Collage: {Student.col_name}")

# print("\n" + "="*50 + "\n")

# # 2. ENCAPSULATION - Data Hiding
# print("=== 2. ENCAPSULATION ===")

# class BankAccount:
#     def __init__(self, account_holder, initial_balance=0):
#         self.account_holder = account_holder
#         self._balance = initial_balance  # Protected variable
#         self.__pin = 1234  # Private variable
    
#     # Public method
#     def deposit(self, amount):
#         if amount > 0:
#             self._balance += amount
#             return f"{amount} rupees deposit kiye gaye. Balance: {self._balance}"
#         return "Invalid amount"
    
#     # Public method
#     def withdraw(self, amount, pin):
#         if pin != self.__pin:
#             return "Wrong PIN!"
#         if amount > self._balance:
#             return "Insufficient balance!"
#         self._balance -= amount
#         return f"{amount} rupees withdraw kiye. Balance: {self._balance}"
    
#     # Getter method
#     def get_balance(self):
#         return self._balance
    
#     # Private method
#     def __validate_transaction(self, amount):
#         return amount > 0 and amount <= self._balance

# account = BankAccount("Mohammad Ayan", 5000)
# print(account.deposit(2000))
# print(account.withdraw(1000, 1234))
# print(f"Balance: {account.get_balance()}")

# # print(account.__pin)  # Error - private variable access nahi kar sakte directly
# print("\n" + "="*50 + "\n")

# # 3. INHERITANCE - Virasat
# print("=== 3. INHERITANCE ===")

# # Parent/Base class
# class Vehicle:
#     def __init__(self, brand, model, year):
#         self.brand = brand
#         self.model = model
#         self.year = year
#         self.is_running = False
    
#     def start_engine(self):
#         self.is_running = True
#         return f"{self.brand} {self.model} ka engine start ho gaya!"
    
#     def stop_engine(self):
#         self.is_running = False
#         return f"{self.brand} {self.model} ka engine band ho gaya!"
    
#     def vehicle_info(self):
#         return f"Vehicle: {self.brand} {self.model} ({self.year})"

# # Child class - Single Inheritance
# class Car(Vehicle):
#     def __init__(self, brand, model, year, doors):
#         super().__init__(brand, model, year)  # Parent constructor call
#         self.doors = doors
#         self.fuel_type = "Petrol"
    
#     def honk(self):
#         return "Beep Beep! Car horn baj raha hai!"
    
#     # Method Overriding
#     def vehicle_info(self):
#         return f"Car: {self.brand} {self.model} ({self.year}) with {self.doors} doors"

# # Child class
# class Bike(Vehicle):
#     def __init__(self, brand, model, year, engine_cc):
#         super().__init__(brand, model, year)
#         self.engine_cc = engine_cc
    
#     def wheelie(self):
#         return f"{self.brand} {self.model} wheelie kar rahi hai!"

# # Objects create karte hain
# car = Car("Maruti", "Swift", 2023, 4)
# bike = Bike("Royal Enfield", "Classic", 2023, 350)

# print(car.vehicle_info())
# print(car.start_engine())
# print(car.honk())

# print(bike.vehicle_info())
# print(bike.wheelie())

# print("\n" + "="*50 + "\n")

# # 4. POLYMORPHISM - Ek se zyada roop
# print("=== 4. POLYMORPHISM ===")

# class Animal:
#     def make_sound(self):
#         pass  # Abstract method
    
#     def move(self):
#         return "Animal is moving"

# class Dog(Animal):
#     def make_sound(self):
#         return "Bhow Bhow!"
    
#     def move(self):
#         return "Dog is running"

# class Cat(Animal):
#     def make_sound(self):
#         return "Meow Meow!"
    
#     def move(self):
#         return "Cat is jumping"

# class Cow(Animal):
#     def make_sound(self):
#         return "Moo Moo!"

# # Polymorphism in action
# animals = [Dog(), Cat(), Cow()]

# for animal in animals:
#     print(f"Sound: {animal.make_sound()}")
#     print(f"Movement: {animal.move()}")
#     print()

# print("\n" + "="*50 + "\n")

# # 5. ABSTRACTION - ABC Module use karte hain
# print("=== 5. ABSTRACTION ===")

# from abc import ABC, abstractmethod

# class Shape(ABC):
#     @abstractmethod
#     def area(self):
#         pass
    
#     @abstractmethod
#     def perimeter(self):
#         pass
    
#     # Concrete method
#     def description(self):
#         return "This is a geometric shape"

# class Rectangle(Shape):
#     def __init__(self, length, width):
#         self.length = length
#         self.width = width
    
#     def area(self):
#         return self.length * self.width
    
#     def perimeter(self):
#         return 2 * (self.length + self.width)

# class Circle(Shape):
#     def __init__(self, radius):
#         self.radius = radius
    
#     def area(self):
#         return 3.14159 * self.radius * self.radius
    
#     def perimeter(self):
#         return 2 * 3.14159 * self.radius

# # Objects
# rect = Rectangle(5, 3)
# circle = Circle(4)

# print(f"Rectangle - Area: {rect.area()}, Perimeter: {rect.perimeter()}")
# print(f"Circle - Area: {circle.area():.2f}, Circumference: {circle.perimeter():.2f}")

# print("\n" + "="*50 + "\n")

# # 6. CLASS METHODS aur STATIC METHODS
# print("=== 6. METHOD TYPES ===")

# class Employee:
#     company_name = "Tech Solutions Pvt Ltd"
#     total_employees = 0
    
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#         Employee.total_employees += 1
    
#     # Instance method
#     def work(self):
#         return f"{self.name} is working"
    
#     # Class method - class variable access kar sakta hai
#     @classmethod
#     def get_company_info(cls):
#         return f"Company: {cls.company_name}, Total Employees: {cls.total_employees}"
    
#     @classmethod
#     def create_intern(cls, name):
#         return cls(name, 15000)  # Intern ka default salary
    
#     # Static method - class ya instance variables access nahi kar sakta
#     @staticmethod
#     def is_working_day(day):
#         working_days = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday']
#         return day in working_days

# # Usage
# emp1 = Employee("Amit", 50000)
# emp2 = Employee("Sneha", 60000)
# intern = Employee.create_intern("Rahul")

# print(emp1.work())
# print(Employee.get_company_info())
# print(f"Is Saturday working day? {Employee.is_working_day('Saturday')}")

# print("\n" + "="*50 + "\n")

# # 7. MULTIPLE INHERITANCE
# print("=== 7. MULTIPLE INHERITANCE ===")

# class Flyable:
#     def fly(self):
#         return "Flying in the sky!"

# class Swimmable:
#     def swim(self):
#         return "Swimming in water!"

# class Duck(Animal, Flyable, Swimmable):
#     def make_sound(self):
#         return "Quack Quack!"

# duck = Duck()
# print(duck.make_sound())
# print(duck.fly())
# print(duck.swim())

# print("\n" + "="*50 + "\n")

# # 8. PROPERTY DECORATOR - Getter aur Setter
# print("=== 8. PROPERTIES ===")

# class Temperature:
#     def __init__(self):
#         self._celsius = 0
    
#     @property
#     def celsius(self):
#         return self._celsius
    
#     @celsius.setter
#     def celsius(self, value):
#         if value < -273.15:
#             raise ValueError("Temperature cannot be below absolute zero!")
#         self._celsius = value
    
#     @property
#     def fahrenheit(self):
#         return (self._celsius * 9/5) + 32
    
#     @fahrenheit.setter
#     def fahrenheit(self, value):
#         self._celsius = (value - 32) * 5/9

# temp = Temperature()
# temp.celsius = 25
# print(f"Temperature: {temp.celsius}°C = {temp.fahrenheit}°F")

# temp.fahrenheit = 100
# print(f"Temperature: {temp.celsius:.2f}°C = {temp.fahrenheit}°F")

# print("\n" + "="*50 + "\n")

# # 9. SPECIAL/MAGIC METHODS
# print("=== 9. MAGIC METHODS ===")

# class Book:
#     def __init__(self, title, author, pages):
#         self.title = title
#         self.author = author
#         self.pages = pages
    
#     def __str__(self):  # print() ke liye
#         return f"'{self.title}' by {self.author}"
    
#     def __repr__(self):  # debugging ke liye
#         return f"Book('{self.title}', '{self.author}', {self.pages})"
    
#     def __len__(self):  # len() function ke liye
#         return self.pages
    
#     def __eq__(self, other):  # == comparison ke liye
#         return self.title == other.title and self.author == other.author
    
#     def __add__(self, other):  # + operator ke liye
#         return self.pages + other.pages

# book1 = Book("Python Programming", "John Doe", 300)
# book2 = Book("Data Science", "Jane Smith", 450)

# print(book1)  # __str__ call hoga
# print(len(book1))  # __len__ call hoga
# print(f"Total pages: {book1 + book2}")  # __add__ call hoga

# print("\n" + "="*60)
# print("🎉 PYTHON OOP CONCEPTS COMPLETE! 🎉")
# print("="*60)







# basic code 
class student:
    def __init__(self,phy,chem,math):
        self.phy = phy
        self.chem = chem
        self.math = math
        
    @property
    def percentage(self):
        return "you have score",str((m1 + m2 + m3) / 3) +"%"

s1 = student 
m1 = int(input("enter your phy marks:- "))
m2 = int(input("enter your chem marks:- "))
m3 = int(input("enter your math marks:- "))
    
print(s1.percentage)


