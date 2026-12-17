import os
name = input("What is your name?  ")
os.system('cls')
print(f"Hello po, {name}! \nWhat do you want to know?\n")

def act1():
    print("-------Typing Test-------")
    print("Maezzy M. Loveria\nMaezzy M. Loveria\nMaezzy M. Loveria\n" \
    "Maezzy M. Loveria\nMaezzy M. Loveria\nMaezzy M. Loveria\nMaezzy M. Loveria\n" \
    "Maezzy M. Loveria\nMaezzy M. Loveria\nMaezzy M. Loveria\n\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n")

def act2():
    print("Hello World and Hi to You!")

def act3():
    #integer variable
    boys = 34
    gorls = 20

    #float variable
    myBalance = 10000.789

    #string variable
    mySurname = "loveria"
    password = "siano123ay456"

    #boolean variable
    isHuman = True

    print("i am ", mySurname)
    print("i am ", mySurname)
    print("my password is ", password)

def act4():
    motto1 = "ewan, \nkahit \b\b\bano na"
    ano = "The Quick Brown \t\t\tFox Jumps Over The Lazy Dog."

    print(motto1)
    print(ano)

def act5():
    a = 45
    b = 3
    sum = a + b
    diff = a - b

    print("The sum of ",a,"plus ",b,"is ", sum)
    print("The sum of ",a,"minus ",b,"is ", diff)
    print("The sum of ",a,"times ",b,"is ", a*b)
    print("The sum of ",a,"divide ",b,"is ", a/b)
    print("The sum of ",a,"round down ",b,"is ", a//b)
    print("The sum of ",a,"exponents ",b,"is ", a**b)

def act6():
    name = input("what is your name?" )
    print("hi, ", name, ", how are you doing today?")
    x = eval(input("Enter a number ---->  "))
    print(type(x))

def act7():
    total = 0

    n1 = eval(input("Enter a number --> "))
    total = total + n1

    n2 = eval(input("Enter a number --> "))
    total1 = total + n2
    
    n2 = eval(input("Enter a number --> "))
    total = total1 + n2
    
    n3 = eval(input("Enter a number --> "))
    total = total + n3
    
    n4 = eval(input("Enter a number --> "))
    total = total + n4
    
    n5 = eval(input("Enter a number --> "))
    total1 = total + n5
    
    n6 = eval(input("Enter a number --> "))
    total = total + n6
    
    n7 = eval(input("Enter a number --> "))
    total = total + n7
    
    n8 = eval(input("Enter a number --> "))
    total = total + n8
    
    n9 = eval(input("Enter a number --> "))
    total = total + n9
    
    
    print("The sum is ", total)

def act8():
    hobbies = " " #blank sting

    h = input("What are your hobbies? --> ")
    hobbies += h + ", "

    h = input("What else? --> ")
    hobbies += h +", "

    print("so my hobbies are", hobbies)

def act9():
    x = 5
    y = 5
    text1 = 'sample'
    text2 = 'sample'
#1
    print( x > y)
    
    print(x < y)
    
    print(x <= y)
    
    print(x >= y)

    print(x == y)

    print(text1 == text2)

    print(text1 <= text2)

def act10():
    a = 12
    b = 9
    c = 3



    print(a < b or c > a and c == b)

    print( not (a < b or c > a and c == b))

#print(c >= a and b < a) 

def act11():
    username = 'maezerus'
    password = 'taekabata'

    un = input('Input Username ---> ')
    p = input('Input Username ---> ') 

    if username == un and p == password :
        print("ACESS GRANTED")
    else :
        print("ACESS DENIED")

def act12():
    import getpass

    username = 'maezerus'
    password = 'taekabata'

    un = input('Input Username ---> ')
    p = getpass.getpass('Input Username ---> ') 

    if username == un and p == password :
        print("ACESS GRANTED")
    else :
        print("ACESS DENIED")

def act13():
    age = int(input("Enter your age: "))
    is_employed = bool(input("Are you employed? "))
    credit_score = eval(input("What is your credit score? "))
    annual_income = eval(input("Enter your annual income: "))
    has_collateral = bool(input("Do you have collateral? "))

    if age >= 12 and is_employed == True:
        print("pd piru dipindi")
    

    else: print("wala kang trabaho")

    if annual_income>= 100000:
        print("4.5%")

def act14():
    age = int(input("Enter your age --->"))
    is_employed = bool(input("Are you currently employed? --->"))
    credit_score = int(input("Enter your credit score --->"))
    annual_income = float(input("How much is your annual income? --->"))
    has_collateral = bool(input("Do you have any collateral (True / False) ---> "))

    base_rate = 0.0

    if age >= 21 and is_employed == True:
        print("Applicant passed baseline requirement")
        if credit_score >= 750: #tier1
            print("You have a high credit score!!")
            if annual_income >= 100000:
                base_rate = 4.5
                print("You have a high salary and high credit score, your interest rate is", base_rate)
            else: 
              base_rate = 5.0
              print("You have a high salary and high credit score, your interest rate is", base_rate)
        elif credit_score >= 600 and credit_score < 750:
            if has_collateral == True:
              base_rate = 7.0
              print("You have a high salary and high credit score, your interest rate is", base_rate)
        else: 
             print("Failed")

    else:
        print("Rejected: Fails baseline criteria")

def act15():
    for count in range(20):
        print("GOING BACK TO WHEN")
        name = input("What is your name?  ")
        print("Hi, there  ", name)

print("WOW GANUN BA")

def act16():
   for nun in range(0, 11, 2):
    print("nun")

def act17():
    for nun in range(10, 0, 1):
        print(nun)


    for engk in range(1, 11, 1):
       print(engk, end=" ") 

def act18():
    #washing machine

    for verse in range(10, 0, -1):
        for ink in range(1, 100, 1):
            print(ink, end=" ")
            print("=IM NOT HERE")

def act19():
    #washing machine 1

    for verse in range(1, 6):
        for ink in range(1, verse + 2):
            print("*", end=" ")
        print("-", verse)

def act20():
    from getpass import getpass

    u =  "maezzy123"
    p = "01234"

    isLogin = False #trigger

    while isLogin == False:

        user = input("Please input username --->")
        password = getpass.getpass("Enter your password --->")
    
        if user == u and password == p:
           print("LOGIN SUCCESSFULLY!")
           isLogin = True
    
        else:
            print("PLASE TRY AGAIN")
            isLogin = False

def act21():
    sum = 0 

    golang = True

    while golang == True:
        x = int(input("Enter a number: "))

        if x == 0:
            print("Loop Terminated")
            print("Total of all numbers is",sum)
            break
        else:
            print("continue loop")
            sum += x
            print("current total is",sum)
            continue

def act22():
    fruit_basket = ["Longgan", "Atis", "Duhat", "Atis", "Kaimito", "Sampalok"]
    print(fruit_basket)

    fruit_basket.append("Katmon")
    fruit_basket.append("Chico")
    fruit_basket.append("Mabolo")
    fruit_basket.append("Watermelon")
    fruit_basket.append("saging")
    fruit_basket.append("santol")
    print(fruit_basket)
    fruit_basket.insert(1, "pili")
    print(fruit_basket)
    fruit_basket.pop()
    print(fruit_basket)
    print(fruit_basket[5])
    print(fruit_basket[5:8])

def act23():
    #arime - concept

    shonem = []
    antasy = []
    china = []
    adventure = []
    isckai = []

    while True:
        dans = input("do you have knoledge about china?---> yes/no")

        if dans == 'yes':
            print("What do you know?>>>>>>>  ")
            print("1 shonem \n2 fantasy \n3 china \n4 adventure \n5 isckai")

            choice = int(input("Put it here  >   "))

            if choice == 1:
                print("SHONEM")
                anything = input("Write anything that you know about china")
                shonem.append('anything')
                print("List of shonem")
                print(shonem)
                beb = input("Do you want to still continue? YES/NO--->   ")
                if beb == "yes":
                    continue
                else:
                    break
            else:
                print("YOU DONT HAVE THE RIGHT TO CONTINUE ANYMORE. SORRY!")

def act24():
    #JEEPNEY SIMULATOR (interactive)

    route = ["Terminal", "Perez Park", "Pacific Mall"]
    passenger = [ ]
    SEATS = 6
    FARE = 13
    total = 0

    while True:
        print()
        print(len(passenger), "of", SEATS, "seats")
        print("1 sakay \n2 priority seats \n3 para po!!!")
        print("4 baba sa pinto \n5 baba sa harap")
        print("6 seat check \n7 balikan \n8 exit")
        choice = input("choice:  ")

        if choice == "1":
            if len(passenger) == SEATS:
                print("wala na po, puno na!")
            else:
                name = input("name:   " )
                passenger.append(name)
                total = total + FARE 
                print(name, "boarded at the back.")

        elif choice == "2":
            if len(passenger) == SEATS:
                print("PUNO NA NGANI")
            else:
                name = input("name:   " )
                passenger.insert(0, name)
                total = total + FARE 
                print(name, "took the priority seat.")

        elif choice == "3":
                name = input("sino pong bababa?")
                if name in passenger:
                    passenger.remove(name)
                    print(name, "baba na po. INGATTT")
                else:
                    print(name, "is not on this jeep.")

        elif choice == "4":
            if len(passenger) == 0:  
                print(name, "ubos na ang aking pasahero :<")
            else:
                left = passenger.pop( )
                print(left, "got off at the door.")

        elif choice == "5":
            if len(passenger) == 0:  
                    print(name, "ubos na ang aking pasahero :<")
            else:
                    front = passenger.pop(0)
                    print(front, "got off at the front.")

        elif choice == "6":
            for i in range(len(passenger)):
                print("Seat", i + 1, passenger[i])

        elif choice == "7":
            route.reverse()
            print("Route: ", route)

        elif choice == "8":
            print("Total fare today:", total)
            break
        else:
            print("invalid choice.")

def act25():
    def taga_triangle(number):
        for x in range(number, 0, -1):
            for y in range(1, x+1):
                print("*", end=" ")
            print( )

    def sum(x, y):
        return x+y


    def box(size):
        for x in range(size+1):
            for y in range(size+1):
                if y == 0 or x == 0 or x == size or y == size:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
                print( )


    def my_factorial(number):
        fact = 1
        for x in range(number, 0, -1):
            fact *= x
        return fact

def act26():
    from activity25 import taga_triangle
    from activity25 import box
    from activity25 import sum
    from activity25 import my_factorial
    import os

    while True:
        print("MIMI MENU")
        print("SELECT AN OPTION")
        print("1 - Triangle")
        print("2 - SUM")
        print("3 - Box")
        print("4 - Factorial")
        print("5 - EXIT")
        choose = int(input("Which option to go? ---->  "))

        if choose == 1:
            os.system("cls")
            print("TAGA TRIANGLE")
            size = int(input("SIZE NG TRIANGLE ---> "))
            taga_triangle(size)
            continue

        elif choose == 2:
            print("SIMPLE SUMMATION")
            num1 = int(input("number 1 --> "))
            num2 = int(input("number 2 --> "))
            print(f"the sum of {num1} and {num2} is{sum(num1, num2)}")
            continue

        elif choose == 3:
            print("BOX")
            size = int(input("INPUT ANY NUMBER ---> "))
            box(size)
            continue

        elif choose == 4:
            print("FACTORIAL")
            num = int(input("input any number ---> "))
            print(f"the Factorial of {num} and is {my_factorial (num)}")
            continue

        elif choose == 5:
            print("SYSTEM EXIT")
            break
        else:
            print("INVALID CHOICE!")
            continue


def cc1():
    star = "\t\t\t\t\t\t\t\t\t\t\t\t\t*"
    star1 = "\n\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*"
    star3 = "\n\t\t\t\t\t\t\t\t\t*\t\t\t\t\t\t\t\t*"
    star4 = "\n\t\t\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t*"
    star5 = "\n\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"
    star6 = "\n\t\t\t*"
    Name = "\t\t\t\t\t\t\t\tHI! My Name is Maezzy M. Loveria"
    star6_2 = "\t\t\t\t\t\t\t\t*"
    star7 = "\n\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"
    star8 = "\n\t\t\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t*"
    star9 = "\n\t\t\t\t\t\t\t\t\t*\t\t\t\t\t\t\t\t*"
    star10 = "\n\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*"
    star11 = "\n\t\t\t\t\t\t\t\t\t\t\t\t\t*"
    space = "\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n"




    print(space, star, star1, star3, star4, star5, star6, Name, star6_2, star7, star8, star9, star10, star11)

def cc2():
    money = input("Enter amount to deposit")

    print("=========== PH PESO DENOMINATION BREAK DOWN =============")
    print("CURRENT MONEY IS =====>", money)

    libo = money // 1000 #935 -> how to brimg down this value 8.935
    libo_sukli = money % 1000 # 935

    five_h = libo_sukli // 500
    five_sukli = money % 1000 # 935


    print("1000 - ", )
    two_h = libo_sukli // 200 
    two_sukli = money % 1000 # 935
    one_h = libo_sukli // 100
    one_sukli = money % 1000 # 935
    fifty = libo_sukli // 50
    fifty_sukli = money % 1000 
    twenty = libo_sukli // 20
    twenty_sukli = money % 1000
    five  = libo_sukli // 5
    five_sukli = money % 1000
    one = libo_sukli // 1
    one_sukli = money % 1000

    print("1000 - ",)
    print("500 - ",)
    print("200 - ",)
    print("100 - ",)
    print("50 -",)
    print("5 - ",)
    print("1 - ",)
    print("=========================================================")


    print("Money to deposit", money)

def cc3():
    Sender Name = input("Name of sender? --->")
    Type of Item = input("Type of Item? --->")
    Is Fragile= bool(input("Is it fragile? (Enter \"yes\" if yes, press Enter if no) --->"))
    weight = float(input("What's the weight of the object? (in kg) --->"))
    is express = bool(input("distance "in km) ---->"))
    is international = bool(input(is it international? (Enter \"yes\" if yes, press Enter if no))


#Calculating base cost

    base cost = (weight * 2.5) * (distance * .15)

#Free shipping

    if weight <= 2 and distance >= 100 and is express == False and is international == False
 	    print("Free Shipping!!")
 	    Total = 0


#International Express

    elif is express == True and is express == True :
 	    print("Package is International is applied")
 	    Total = (base cost * 1.4) + 50

#Express or Heavy International

    elif is express == True or (is_international == True and weight > 20) :
 	    print("Package is Express or Heavy International is applied")
 	    Total = (base_cost * 1.2) + 25

#Oversized

    elif weight > 30 or distance > 1000 :
 	    print("Oversized is aplied")
 	    Total = base cost + 30

#Standard rate

    else: 
 	    Total = base_cost
 	    print("Standard rate is applied")

    print("--------------------------------------------------------")
    print("Name of Sender", Sender Name)
    print("Type of Item", Type of Item)
    print("Total Output : PHP ", Total)

def cc4():
    for x in range(10, 0, -1):
        for y in range(0, x):
            print("*", end= " ")
        print( )

    for x in range(1, 6,):
        for y in range(x):
            print(x, end=" ")
        print(x)

def cc5():
    size = int(input("input size of X --->"))

    for x in range(size):
        for y in range(size):
            if x + y ==size - 1 or y == x:
                print("*", end= " ")
            else:
                print(" ",end= " ")
        print( )

def cc6():
    d = 1
    size = int(input("input size of X --->"))

    for x in range(5):
        for y in range(x + 1):
            print(d, end= " ")
               d = d + 1
        print( )

def cc7():
   n = int(input("Enter number of stars in the widest row: "))

   for i in range(1, n + 1):
        print(" " * (n - i) + "* " * i)
    for i in range(n - 1, 0, -1):
        print(" " * (n - i) + "* " * i)

def condi1():
    print("The \"IF\" Statement")
    print("\nHOW TO USE:")
    print("age = 20\n if age >=18:\n\tprint(\"Eligible to vote.\")")


def condi2():
    print("The \"ELIF-ELSE\" Statement")
    print("\nHow IT WORKS:\n")
    print("""age = 25
    if age <= 12:
        print(\"Child\")
    elif age <= 19:
        print(\"Teenager\")
    else:
        print(\"Adult\")""")

def condi3():
    print("The \"IF-ELSE\" Statement")
    print("\nHow IT WORKS:\n")
    print("""age = 10
if age <= 12:
    print(\"Travel for free.\")
else:
    print(\"Pay for ticket.\")""")
    
def condi4():
    print("The \"IF-ELSE\" Statement")
    print("\nHow IT WORKS:\n")
    print("""age = 70
is_member = True

if age >= 60:
    if is_member:
        print(\"30% senior discount!\")
    else:
        print(\"20% senior discount.\")""")


def func1():
    print("This Is Arithmetic Function")
    print("\nThere's different kind of which is:")
    print("    addition = a + b\n   " \
    " subtraction = a - b\n    multiplication = a * b\n    division = a / b\n    " \
    "")
    print("\nHow it Works:\n")
    print("def calculate(a, b):\n    print(a + b)\n    " \
    "print(a - b)\n    print(a * b)\n    " \
    "print(a / b)\n\ncalculate(10, 5)\n Output: 15, 5, 50, 2.0")

def func2():
    print("This Is Defined Function")
    print("\nHow it Works:\n")
    print('''def calculate_area(width, height):
    return width * height

    print(calculate_area(5, 4))  \nOutput: 20''')

def list1():
    print("This Is Single-Type List")
    print("\nHow it Works:\n")
    print('''numbers = [10, 20, 30]
    fruits = ["apple", "banana", "cherry"]

    print(fruits)  # Output: ['apple', 'banana', 'cherry']''')
    
def list2():
    print("This Is Mixed-Type List")
    print("\nHow it Works:\n")
    print('''mixed = [25, "Alice", 5.8, True]

    print(mixed)  # Output: [25, 'Alice', 5.8, True]''')

def list3():
    print("This Is List Append")
    print("\nHow it Works:\n")
    print('''fruits = ["apple", "banana"]
    fruits.append("cherry")

    print(fruits)  # Output: ['apple', 'banana', 'cherry']''')

def loop1():
    print("This Is For Loop")
    print("\nHow it Works:\n")
    print('''for i in range(1, 4):
    print(i)  # Output: 1, 2, 3''')

def loop2():
    print("This Is While Loop")
    print("\nHow it Works:\n")
    print('''count = 1
while count <= 3:
    print(count)
    count += 1  # Output: 1, 2, 3''')

def loop3():
    print("This Is Nested Loop")
    print("\nHow it Works:\n")
    print('''for x in range(2):
    for y in range(2):
        print(x, y)  # Output: (0,0), (0,1), (1,0), (1,1)''')

def op1():
    print("This Is Arithmetic Operators")
    print("\nHow it Works:\n")
    print('''a = 10
    b = 3

    print(a + b)   # Addition: 13
    print(a - b)   # Subtraction: 7
    print(a * b)   # Multiplication: 30
    print(a / b)   # Division: 3.3333333333333335
    print(a % b)   # Modulus (Remainder): 1
    print(a ** b)  # Exponentiation (Power): 1000
    print(a // b) # Floor Division: 3''')

def op2():
    print("This Is Assignment Operators")
    print("\nHow it Works:\n")
    print('''x = 10
    x += 5   # Same as x = x + 5
    print(x)  # Output: 15

    x -= 3   # Same as x = x - 3
    print(x)  # Output: 12''')

def op3():
    print("This Is Comparison Operators")
    print("\nHow it Works:\n")
    print('''a = 10
    b = 5

    print(a == b)  # Equal to: False
    print(a != b)  # Not equal to: True
    print(a > b)   # Greater than: True
    print(a < b)   # Less than: False''')

def print1():
    print("This Is Basic Print Statement")
    print("\nHow it Works:\n")
    print('''print("Hello, World!")
print(123)

# Output:
# Hello, World!
# 123''')

def print2():
    print("This Is Print with Separators")
    print("\nHow it Works:\n")
    print('''print("Apple", "Banana", "Cherry", sep=" - ")

# Output: Apple - Banana - Cherry''')

def print3():
    print("This Is Print with End Parameter")
    print("\nHow it Works:\n")
    print('''print("Hello", end=" ")
print("World!")

# Output: Hello World!''')
    
def print4():
    print("This Is Print with f-Strings")
    print("\nHow it Works:\n")
    print('''name = "Alice"
age = 20

print(f"My name is {name} and I am {age} years old.")
# Output: My name is Alice and I am 20 years old.''')

def print5():
    print("This Is Print with Escape Characters")
    print("\nHow it Works:\n")
    print('''print("Line 1\\nLine 2")       # New line
print("Column 1\\tColumn 2") # Tab space
print("She said \\"Hi!\\"")    # Double quotes''')

def var1():
    print("This Is String Variable")
    print("\nHow it Works:\n")
    print('''name = "Alice"
greeting = 'Hello'

print(name)      # Output: Alice
print(greeting)  # Output: Hello''')

def var2():
    print("This Is Integer Variable")
    print("\nHow it Works:\n")
    print('''age = 20
year = 2026

print(age)   # Output: 20
print(year)  # Output: 2026''')

def var3():
    print("This Is Float Variable")
    print("\nHow it Works:\n")
    print('''price = 19.99
height = 5.6

print(price)   # Output: 19.99
print(height)  # Output: 5.6''')

def var4():
    print("This Is Boolean Variable")
    print("\nHow it Works:\n")
    print('''is_student = True
is_logged_in = False

print(is_student)    # Output: True
print(is_logged_in)  # Output: False''')

def var5():
    print("This Is Multiple Variable Assignment")
    print("\nHow it Works:\n")
    print('''x, y, z = "Apple", "Banana", "Cherry"

print(x)  # Output: Apple
print(y)  # Output: Banana
print(z)  # Output: Cherry''')



    # =========================================================================================== #

    #Do you want to continue statement
def ans():
    ans = input("Do you want to continue? yes/no  ").lower()
    if ans == "yes":
        return
    elif ans == "no":
        main_menu()
    else:
        raise SystemExit("Invalid Option")
    
def variables():
    while True:
        os.system('cls')
        print("PLEASE SELECT FROM THE FOLLOWING LISTS")
        print("String Variable        [1]")
        print("Integer Variable       [2]")
        print("Float Variable         [3]")
        print("Boolean Variable       [4]")
        print("Multiple Assignment    [5]")
        print("---------EXIT--------- [0]")

        choice = int(input("Please Select A number: "))
        if choice == 1:
            var1()
        elif choice == 2:
            var2()
        elif choice == 3:
            var3()
        elif choice == 4:
            var4()
        elif choice == 5:
            var5()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        ans()
    
def print_statements():
    while True:
        os.system('cls')
        print("PLEASE SELECT FROM THE FOLLOWING LISTS")
        print("Basic Print            [1]")
        print("Print with Separators  [2]")
        print("Print with End         [3]")
        print("Print with f-Strings   [4]")
        print("Escape Characters      [5]")
        print("---------EXIT--------- [0]")

        choice = int(input("Please Select A number: "))
        if choice == 1:
            print1()
        elif choice == 2:
            print2()
        elif choice == 3:
            print3()
        elif choice == 4:
            print4()
        elif choice == 5:
            print5()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        ans()
    
def operators():
    while True:
        os.system('cls')
        print("PLEASE SELECT FROM THE FOLLOWING LISTS")
        print("Arithmetic Operators [1]")
        print("Assignment Operators [2]")
        print("Comparison Operatos  [3]")
        print("--------EXIT-------- [0]")

        choice = int(input("Please Select A number: "))
        if choice == 1:
            op1()
        elif choice == 2:
            op2()
        elif choice == 3:
            op3()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        ans() 


    #loops
def loops():
    while True:
        os.system('cls')
        print("PLEASE SELECT FROM THE FOLLOWING LISTS")
        print("For Loops       [1]")
        print("While Loops     [2]")
        print("Nested Loops    [3]")
        print("------EXIT------[0]")

        choice = int(input("Please Select A number: "))
        if choice == 1:
            loop1()
        elif choice == 2:
            loop2()
        elif choice == 3:
            loop3()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        ans() 

    #lists
def lists():
    while True:
        os.system('cls')
        print("PLEASE SELECT FROM THE FOLLOWING LISTS")
        print("Single List [1]")
        print("Mixed List  [2]")
        print("Append      [3]")
        print("----EXIT----[0]")

        choice = int(input("Please Select A number: "))
        if choice == 1:
            list1()
        elif choice == 2:
            list2()
        elif choice == 3:
            list3()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        ans() 
    

    #Conditional
def conditional():
    while True:
        os.system('cls')
        print("PLEASE SELECT FROM THE FOLLOWING CONDITION")
        print("\"IF\" STATEMENT          [1]")
        print("\"ELIF-ELSE\" STATEMENT   [2]")
        print("\"IF-ELSE\" STATEMENT     [3]")
        print("\"NESTED\" STATEMENT      [4]")
        print("-----------EXIT---------- [0]")

        choice = int(input("Please Select A Number: "))
        if choice == 1:
            condi1()
        elif choice == 2:
            condi2()
        elif choice == 3:
            condi3()
        elif choice == 4:
            condi4()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID INPUT")
        print("\n\n")
        ans()    

    # For Functions
def functions():
    while True:
        os.system('cls')
        print("PLEASE SELECT FROM THE FOLLOWING FUNCTIONS")
        print("Arithmetic Functions [1]")
        print("Defined Functions    [2]")
        print("---------EXIT--------[0]")

        choice = int(input("Please Select A Number: "))
        if choice == 1:
            func1()
        elif choice == 2:
            func2()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break            
        else:
            print("INVALID INPUT")
        print("\n\n")
        ans() 




    #For the Activities
def activities():
    while True:
        os.system('cls')
        print("SELECT FROM THE FOLLOWING ACTIVITIES:")
        print("ACTIVITY 1 [1]")
        print("ACTIVITY 2 [2]")
        print("ACTIVITY 3 [3]")
        print("ACTIVITY 4 [4]")
        print("ACTIVITY 5 [5]")
        print("ACTIVITY 6 [6]")
        print("ACTIVITY 7 [7]")
        print("ACTIVITY 8 [8]")
        print("ACTIVITY 9 [9]")
        print("ACTIVITY 10 [10]")
        print("ACTIVITY 11 [11]")
        print("ACTIVITY 12 [12]")
        print("ACTIVITY 13 [13]")
        print("ACTIVITY 14 [14]")
        print("ACTIVITY 15 [15]")
        print("ACTIVITY 16 [16]")
        print("ACTIVITY 17 [17]")
        print("ACTIVITY 18 [18]")
        print("ACTIVITY 19 [19]")
        print("ACTIVITY 20 [20]")
        print("ACTIVITY 21 [21]")
        print("ACTIVITY 22 [22]")
        print("ACTIVITY 23 [23]")
        print("ACTIVITY 24 [24]")
        print("ACTIVITY 25 [25]")
        print("ACTIVITY 26 [26]")
        print("----EXIT---- [0]")


        choice = int(input("Please Enter The Activity Number:  "))
     
        if choice == 1:
            act1()
        elif choice == 2:
            act2()
        elif choice == 3:
            act3()
        elif choice == 4:
            act4()
        elif choice == 5:
            act5()
        elif choice == 6:
            act6()
        elif choice == 7:
            act7()
        elif choice == 8:
            act8()
        elif choice == 9:
            act9()
        elif choice == 10:
            act10()
        elif choice == 11:
            act11()
        elif choice == 12:
            act12()
        elif choice == 13:
            act13()
        elif choice == 14:
            act14()
        elif choice == 15:
            act15()
        elif choice == 16:
            act16()
        elif choice == 17:
            act17()
        elif choice == 18:
            act18()
        elif choice == 19:
            act19()
        elif choice == 20:
            act20()
        elif choice == 21:
            act21()
        elif choice == 22:
            act22()
        elif choice == 23:
            act23()
        elif choice == 24:
            act24()
        elif choice == 25:
            act25()
        elif choice == 26:
            act26()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID OPTION")
        print("\n\n")
        ans()    

    # For the code challange
def code_challenge():
    while True:
        os.system('cls')
        print("SELECT FROM THE FOLLOWING CODE_CHALLENGE")
        print("CODE_CHALLENGE 1 [1]")
        print("CODE_CHALLENGE 2 [2]")
        print("CODE_CHALLENGE 3 [3]")
        print("CODE_CHALLENGE 4 [4]")
        print("CODE_CHALLENGE 5 [5]")
        print("CODE_CHALLENGE 6 [6]")
        print("CODE_CHALLENGE 7 [7]")
        print("------EXIT------ [0]")


        choice = int(input("Please Enter Code_Challenge Number:  "))

        if choice == 1:
            cc1()
        elif choice == 2:
            cc2()
        elif choice == 3:
            cc3()
        elif choice == 4:
            cc4()
        elif choice == 5:
            cc5()
        elif choice == 6:
            cc6()
        elif choice == 7:
            cc7()
        elif choice == 0:
            os.system('cls')
            print("Returning...\n\n")
            break
        else:
            print("INVALID OPTION")
        print("\n\n")
        ans()    



def main_menu():
    while True:
        print("-------MAIN MENU-------")
        print("Please Choose A Number:")
        print("Activities             [1]")
        print("Conditional Statement  [2]")
        print("Code Challenges        [3]")
        print("Functions              [4]")
        print("Lists                  [5]")
        print("Loops                  [6]")
        print("Operators              [7]")
        print("Print Statement        [8]")
        print("Variables              [9]")
        print("---------EXIT--------- [0]")

        choice = int(input("\nPlease Select A Number:  "))
        if choice == 1:
            activities()
        elif choice == 2:
            conditional()
        elif choice == 3:
            code_challenge()
        elif choice == 4:
            functions()
        elif choice == 5:
            lists()
        elif choice == 6:
            loops()
        elif choice == 7:
            operators()
        elif choice == 8:
            print_statements()
        elif choice == 9:
            variables()
        elif choice == 0:
            print("\nTHANK YOU FOR USING THIS MENU!")
            raise SystemExit()
        else:
            raise SystemExit("\nInvalid Option\n")
main_menu()