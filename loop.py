#for loop

print("*************For loop started***********************")

emp_data=["hema","chaitu","nagadevi","bhargavi"]
for i in emp_data:
    print(f"Welcome to python class{emp_data}")

    #range

    print("*************range started************************")

    print("*************stop**********************")

    for i in range(10):
        print(i)

        print("**********************start stop**************************")

        for j in range(0,5):
            print(j)

            print("*********************start stop skip***********************")


            for j in range(0,20,5):
                print(j)

                count=0
                for k in range(9,15):
                    count+=1
                    print(f"{k} ieration count{count}")

                    #Multiplication of table
                    print("**************Multiplication table*********************")
                    for a in range(1,11):
                        print(f"2*{a}X={a*2}")


                        print("*****************Table number input screen**********************")
                        table=int(input("Enter table number"))
                        for b in range(1,11):
                            print(f"{table}X{b}={table}X{b}={table*b}")

    #Nested for loop
    print("*******************Nested for loop*********************")


    for c in range(3):
        for d in range(3):
            print(c,d)
        print("****************range increased**********************")

        for e in range(1,10):
            for f in range(1,10):
            print(e,f)
            #while loop

            print("*****************While loop*************************")
            age=35
            while age>=35:
                print("Age entered 35")
                break
            else:
                print("Age not 35")

                while true:
                    user_name=input("Enter user name")
                    password=int(input("Enter password"))
                    if user_name=="Bhargavi"  and password==1234:
                        print(f"Login success")
                        print(f"Welcome {user_name}")
                        break
                    else:
                        print("Invalid login")

    #Nested While loop
    print("************Nested Whileloop***********************")


    While True:
    print("Hello Everyone")
    print("Welcome to pythonlife")
    break
while True:
    print("Hello everyone welcome to Pythonlife")
    break



outer=0
while outer<3:
    inner=0
    while inner<2:
        print(outer,inner)
        inner+=1
        outer+=1

While True:
user_name=input("Enter user input")
if user_name=="STOP":
    break

#Table input
print("*****************Table input***********************")

table1=int(input("Enter table input number"))
for x in range(1,2):
    for y in range(1,11):
        print(f"{table1} X{y}={table1*y}")

    #Coding exercise

    #sum of square

    print("***************sum of square-range 1,3********************")

    sum=0
    for k in range (1,3):
        result=k**2
        sum+=result
        print(f" sum of 1 to 3 square is {sum}")

        #countdown

        print("**********************countdown 5**************************")
        count_in=int(input("Enter countdown number"))
        count=5
        while count>=count_in:
            print(f"countdown started {count_in}")
            count_in=-1
            if count_in==0:
            break
        #Multiplication Table with Nested for loop
        print("***************************Multiplication Table with Nested for loop***************************")
            table1=int(input("Enter table input number"))
        for x in range(1,2):
            for y in range(1,11):
                print(f"{table1}X{y}={table1*y}")

#Write a Python prorgram the uses a "for"loop to find the sum of all even
#numbers between 0 and 10 (inclusive)
print("****************************sum of even numbers range1,10*********************")
for r in range(1,11):
    if r%2==0:
        print(f"Even number{r}")

#Calculate the sum of all numbers from 1 to a given number
print("**************************sum of all numbers from 1 to a given number****************")

num_in=int(input("Enter input number"))
total=0
t=1
while t<=num_in:
    total+=t
    t+=1

    print(f"{num_in} sum of total value is {total}")

    #Display numbers from a list using loop

    print("***********Display numbers from a list using loop ******************")
    list_1=[1,2,3,10]
    print(f"display numbers {list_1}")

    #Display numbers from 10 to 1 using for loop 
    print("****************Display numbers from 10 to 1 using for loop")
    for n in range(-10,0):
        print(f"display value{n}")

#Write a Python program to print the cubeof all numbers from 1 to a given
#number
print("***************Print the cube of all numbers from 1 to a given number")
num_input=int(input("Enter the number"))
s=1
while s<=num_input:
    print(f"cube of {s}={s**3}")
    s+=1

