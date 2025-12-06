number=int(input("Enter your number"))
if (number%2==0):
    print("The number is even")
else:
    print("The number is odd")

height=float(input("Enter your height in cm"))
weight=float(input("Enter your weight in kg"))
bmi=weight/(height/100)**2
print("Your BMI is",bmi)
if(bmi<18.9):
    print("You are underweight")
elif(bmi<24.9):
    print("You are healthy")
elif(bmi<29.9):
    print("You are overweight")
elif(bmi<34.9):
    print("You are severely overweight")
else:
    print("You are obese")

num=int(input("Enter a number"))
if num>50:
    print("The number is greater than 50")
    if(num%2==0):
        print("The number is even")
    else:
        print("The number is odd")
else:
    print("The number is less than or equal to 50")

import datetime
time=datetime.datetime.now()
print(time)
import calendar
print(calendar.calendar(2025))

