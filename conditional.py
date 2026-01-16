#if statement
age=int(input("Enter age"))
if age>=18:
    print(f"Eligible for Vote{age}")

    #else statement
    user_name=input("Enter user name")
    password=int(input("Password"))
    if user_name=="Aditya"and password==1234:
        print(f"login success")
        print(f"Welcome{user_name}")
    else:
        print("invalid login credentials")

        #elif statement

        marks=int(input("Enter the marks"))
    
    if marks>=90 and marks<=100:
        print(f"you got A grade {marks}")
    elif marks>=80 and marks<=89:
        print(f"you got B grade{marks}")
    elif marks>=60 and marks<=79:
        print(f"you got C grade {marks}")
    elif marks>=35 and marks<=59:
        print(f"you got D grade {marks}")
    elif marks>=0 and marks<=34:
        print(f"you are failed {marks}")
    else:
        print("Enter valid input 0 to 100 to get grades -Entered input marks {marks}")

        if marks>100 and marks <=0:
            print(f"Invalid inputs marks should be 0 to 100-Entered input marks {marks}")
        elif marks>=90:
            print(f"you got A grade {marks}")
        elif marks>=80:
            print(f"you got B grade {marks}")
        elif marks>=60:
            print(f"you got C grade {marks}")
        elif marks>=35:
            print(f"you got D grade {marks}")
        else:
            print(f"you are failed {marks}")
            
            #Nested else-if statement

            user_name2=input("Enter user name")
            password2=int(input("Enter password"))

            if user_name2=="Aditya" or user_name2=="Kishore":
                if password2==1234:
                    print("login success")
                    print(f"Welcome {user__name2}")
                else:
                    print("Invalid password")
            else:
print("Invalid user name")

#short hand if statement
age=int(input("Enter age"))
print(f"{age} eligible to vote"if age>=18 else "not eligible for vote")

#Coding practice

#vowel checker
print("*************Vowel Checker*********************")
vowel_1=input("Enter input")
if vowel_1=="aeiou":
    print(f"Vowel{vowel_1}")
else:
    print(f"not Vowel{vowel_1}")

    #Age Group calculation
    print("******************Age group calculation***********************")
    age2=int(input("Enter age"))
    if age2>=65:
        print(f"Senior{age2}")
    elif age2>=18 and age2<=64:
        print(f"Adult {age2}")
    elif age2>=13 and age2<=17:
        print(f"Teenager {age2}")
    elif age2>=0 and age<=12:
        print(f"child{age2}")
    else:
        print(f"Invalid input")

        #Number classifier

        print("****************Number classifier********************")
        number1=int(input("Enter number"))
        if number1==0:
            print(f"Entered number is{number} Number classifier is zero")
        elif number1>0:
            print(f"Entered number is{number1} Number classifier is positive")
        elif number<0:
            print(f"Entered number is{number} Number classifier is negative")
        else:
            print(f"Entered number is {number1} Number classifier is invalid")

            #leap year checker
            print("*************Leap year checker****************")
            year=int(input("Enter year"))
            if (year % 400==0) or (year % 4==0 and year % 100!=0):
            print(f"{year} is Leap year")
        else:
print(f"{year}is not Leap year")

#Calculator 
print("******************Calculator**************************")
num1=float(input("Enter number1 "))
operator=input("Enter operator(+,-,*,/)")
num2=float(input("Enter number2"))
if operator=='+':
    result=num1+num2
elif operator=='-':
    result=num1-num2
elif operator=='*':
    result=num1*num2
elif  operator=='/':
    result=num1/num2
else:
    print("Invalid operator")
    print(f"result {result}")

    #Short hand if
    print("*****************Short hand if***********************")
    x=int(input("Enter X input value"))
    print(f"{x}Even"if x % 2==0 else "odd" )

    #Discount Calculator
    print("*******************Discount calculator********************")
    price=float(input("Enter the origina price"))
    discount=float(input("Enter the discount percentage"))
    discount_amount=(discount/100)*price
    final_price=price-discount_amount
    print(f"discount amount:Rs{discount_amount}:final price Rs:{final_price}")

    #BMI Calculator
    print("***********************BMI calculator*************************")
    weight=float(input("Enter your weight in kilograms"))
    height=float(input("Enter your height in meters"))

    bmi=weight/(height**2)
    print(f"your BMI is{bmi}")
    if bmi<18.5:
        print("you are underweight")
    elif bmi>=18.5 and bmi<24.9:
        print("you are normal weight")
    elif bmi>=25 and bmi<29.9:
        print("you are over weight")
    else:
        print("you are obese")
