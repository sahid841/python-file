# #classify a person age:chil(<13),teenager(13-19),adult(20-59),adult(60+)

# age=int(input("enter your age:"))

# if age < 13:
#     print("child")
# elif age < 20:
#     print("teenager")
# elif age < 60:
#     print("adult")
# else:
#     print("elder")

# movie ticket price  based on age:$12 for sdult(18+),$8 for child,everyone get a$2 dicount on wednesday

# age=int(input("enter your age:"))
# day=input("enter the day of the week:")

# if age < 18:
#     print("prices of movie ticket is $8")
#     if day == "wednesday":
#         print("you get a $2 discount, so the price is $6")
    
# else:
#     print("prices of movie ticket is $12")
#     if day == "wednesday":
#         print("you get a $2 discount, so the price is $10")

# age=int(input("enter your age:"))
# day=input("enter the day of the week:")

# price=12 if age > 17 else 8

# if day == "wednesday":
#     price -= 2
    
# print(f"the price of the movie ticket is ${price}")


#assign a letter grade based on a student marks score: A(90-100),B(80-89),C(70-79),D(60-69),E(34-59),fail(<34)

# marks=int(input("enter your marks:"))
# if marks >=101:
#     print("check your marks again")
#     exit()

# if marks >= 90:
#     print("your grade is A")
# elif marks >= 80:
#     print("your grade is B")   
# elif marks >= 70:
#     print("your grade is C")
# elif marks >= 60:
#     print("your grade is D")
# elif marks >= 34:
#     print("your grade is E")


# elif marks == 33:
#     print("you have just passed by a grace mark")
# else:
#     print("you have failed")

#determine if a friut is ripe ,overripe,unripe based on it colour

# friut=input("enter the friut:")
# colour=input("enter the colour of the friut:")

# if friut == "banana":
#     if colour == "green":
#         print("the banana is unripe")
#     elif colour == "yellow":
#         print("the banana is ripe")
#     elif colour == "brown":
#         print("the banana is overripe")
#     else:
#         print("invalid colour for banana")
# elif friut == "apple":
#     if colour == "green":
#         print("the apple is unripe")
#     elif colour == "red":
#         print("the apple is ripe")
#     elif colour == "brown":
#         print("the apple is overripe")
#     else:
#         print("invalid colour for apple")

#suggest an actuvity based on the weather :sunny(go for a walk),rainy(read a book),snowy(build a snowman),cloudy(have a picnic)
# weather=input("enter the weather:")

# if weather == "sunny":
#     print("go for a walk")
# elif weather == "rainy":
#     print("read a book")    
# elif weather == "snowy":
#     print("build a snowman")
# elif weather == "cloudy":
#     print("have a picnic")

# order_size=input("enter your order size (small, medium, large):")
# extra_cheese=input("do you want extra cheese? (yes/no):")

# if order_size == "small":
#     price = 8   
# elif order_size == "medium":
#     price = 10
# elif order_size == "large":
#     price = 12
# else:
#     print("invalid order size")
#     exit()

# if extra_cheese == "yes":
#     price += 2

# print(f"the total price of your pizza is ${price}") 

#check if a password is weak(strength<6),medium(strength 6-10),strong(strength>10) based on its length

# password=input("enter your password:")
# length=len(password)

# if length < 6:
#     print("your password is weak")
# elif length <= 10:
#     print("your password is medium")
# else:
#     print("your password is strong")

# determine if a leap year or not
# year=int(input("enter a year:"))

# if year % 4 == 0:
#     if year % 100 == 0:
#         if year % 400 == 0:
#             print(f"{year} is a leap year")
#         else:
#             print(f"{year} is not a leap year")
#     else:
#         print(f"{year} is a leap year")
# else:
#     print(f"{year} is not a leap year")

