# Handcrafted with caffeine, stubbornness, and a suspicious number of print() calls.
# If it works, I meant to do that. If it breaks, it's a feature.
import os

name = input("What is your name?  ")
os.system('cls')
print(f"Hello {name}! \nWhat help do you need for today?\n")
print("(Disclaimer: this program runs on caffeine and 'it works on my machine'.)\n")

def act1():
    print("-------TYPE TEST-------")
    print("Jet Migs C. Soler\nJet Migs C. Soler\nJet Migs C. Soler\n" \
    "Jet Migs C. Soler\nJet Migs C. Soler\nJet Migs C. Soler\nJet Migs C. Soler\n" \
    "Jet Migs C. Soler\nJet Migs C. Soler\nJet Migs C. Soler\n\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n" \
    "Bachelors Of Science In Information Technology\nBachelors Of Science In Information Technology\n")

def act2():
    print("Hello World!")

def act3():
    myAge = 18
    myWeight = 85.3
    myAddress = "Barangay Krusty Krab, Bikini Bottom City"
    password = "hindi kana nya mahal"
    isMarried = True

    print("Im", myAge, "Years Old", "my weight is", myWeight, "Im From", myAddress, "Am i married?", isMarried)

def act4():
    motto = "\"I like nonsense, it wakes up the braincells.\""
    motto2 = "\t\t\"live all you want\""
    motto3 = "\n\n\t\t\"It is what it is\""

    print(motto)
    print(motto2)
    print(motto3)

def act5():
    a = 45
    b = 23
    sum = a+b

    print("The sum of a + b is ", sum)
    print("The sum of a - b is ", 45-23)
    print("The sum of a * b is ", 45*23)
    print("The sum of a / b is ", 45/23)
    print("The sum of a // b is ", 45//23)
    print("The sum of a ** b is ", 45**23)
    print("The sum of a % b is ", 45%23)

def act6():
    name = input("what is your name?" )
    print("hi, ", name, ", how are you doing today?")
    x = eval(input("Enter Number Please ---->  "))
    print(type(x))

def act7():
    total = 0

    numb = eval(input("Enter A Number ----->  "))
    total += numb

    numb = eval(input("Enter A Number ----->  "))
    total **= numb

    numb = eval(input("Enter A Number ----->  "))
    total += numb

    numb = eval(input("Enter A Number ----->  "))
    total %= numb

    numb = eval(input("Enter A Number ----->  "))
    total /= numb

    numb = eval(input("Enter A Number ----->  "))
    total -= numb

    numb = eval(input("Enter A Number ----->  "))
    total -= numb

    numb = eval(input("Enter A Number ----->  "))
    total *= numb

    numb = eval(input("Enter A Number ----->  "))
    total += numb

    numb = eval(input("Enter A Number ----->  "))
    total /= numb

    print("The sum is", total)

def act8():
    hobbies = ""

    h = input("Give Atleast 3 Of Your Hobbies?  ")
    hobbies += h + ", "
    h = input("Give Atleast 3 Of Your Hobbies?  ")
    hobbies += h + ", "
    h = input("Give Atleast 3 Of Your Hobbies?  ")
    hobbies += h + ", "

    print("So your hobbies are:",hobbies)

def act9():
    x = 67
    y = 23
    t1 = "hello"
    t2 = "hi"
    print( x > y )
    print( x < y )
    print( x >= y )
    print( x <= y )
    print( x == y )
    print( x != y )
    print( t1 > t2 )
    print( t1 < t2 )
    print( t1 >= t2 )
    print( t1 <= t2 )
    print( t1 == t2 )
    print( t1 != t2 )

def act10():
    a = 23
    b = 12
    c = 10

    print( a > b and b < c )
    print( a > b or b < c )
    print( not(a > b or b < c ))
    print( a > b and b < c or c != a and c == a or a > b )
    print( a > b and b < c or c > b )

def act11():
    username = "Jetmigs"
    password = "akolangtoguys"

    u = input(" Please input your name  ")
    p = input(" Please input your password  ")

    if username == u and p == password :
        print(" Nice one ")
    else :
        print(" Wehh hecker ka noh ")    

def act12():
    import getpass
    username = "Jetmigs"
    password = "akolangtoguys"

    u = input(" Please input your name  ")
    p = getpass.getpass(" Please input your password  ")

    if username == u and p == password :
        print(" Nice one ")
    else :
        print(" Wehh hecker ka noh ")

def act13():
    age = int(input("what is your age -->"  ))

    if age >= 1 and age <= 5:
        print("INFANT")

    elif age >= 6 and age <= 12:
        print("KID")

    elif age >= 13 and age <= 19:
        print("TEENAGER")

    elif age >= 20 and age <= 29:
        print("EARLY ADULT")

    elif age >= 30 and age <= 45:
        print("ADULT")

    elif age >= 46 and age <= 59:
        print("ADVANCED ADULT")

    elif age >= 60 and age <= 150:
        print("SENIOR")

    else: 
        print("INVALID")

def act14():
    age = int(input('Enter your Age ='))
    is_employed = bool(input('Are you currently employed? (True/False) ='))
    credit_score = int(input('What is your credit score? ='))
    annual_income = float(input('What is your annual income? ='))
    has_collateral = bool(input('Do you have collateral? (True/False) ='))

    if age >= 21 and is_employed == True:
        print ('Accept')
        if credit_score >= 750: 
            print('You have a high credit score!')
            if annual_income >= 100000:
                base_rate = 4.5
                print('You have a high salary and high credit score, your interest is',base_rate)
            else: 
                base_rate = 5.0
                print('You have a high salary and high credit score, your interest is',base_rate)
        elif credit_score >= 600 and credit_score < 750:
            if has_collateral == True:
                base_rate = 7.0
                print('You have a high salary and high credit score, your interest is',base_rate)
            elif annual_income <= 40000:
                print('Low salary with fair credit score')
                base_rate = 9.5
                print('You have a low salary and fair credit score, your interest is ',base_rate)
            else:
                print('You have a fair credit score with no collateral')
                base_rate = 8.0
                print('You have a low salary and fair credit score, your interest is',base_rate)
        elif credit_score < 600:
            print('Rejected: Credit score too low!')
        else: 
            print('Failed')                        
    else:
        print('Rejected: Fails baseline criteria') 

def act15():
    for Jet in range (21):
        print("Pogi ako")
        print("Weh hindi nga?")
    print("opo")

def act16():
    for bilang in range(1, 11, ):
        print(bilang, "- Lab ko si jylian")

def act17():
    for repeat in range(1, 12, 2):
        print(repeat, end=" - ")

def act18():
    for x in range(1, 10, 1):
        for y in range (10, 0, -1):
            print(x, end="  ")
        print("Baterbonia")

def act19():
    for x in range(20, 1, -1):
        for y in range(1, x):
            print("*", end=" ")
        print(" ")

def act20():
    from getpass import getpass

    u = input("What is your username?  ")
    p = input("What password would you like? ")

    isLogin = False
    while isLogin == False:

        user = input("please put your username ---->>  ")
        pword = getpass("Please input your password----->>  ")

        if user == u and pword == p:
            print("LOG IN SUCCESSFUL")
            isLogin = True
        else:
            print("LOG IN FAILED")
            isLogin = False
        print("\n\n")
        ans()

def act21():
    sum = 0
    tuloy = True

    while tuloy == True:
        x = int(input("Please enter your number  "))
        if x == 0:
            print("Loop Terminated")
            break
        else:
            print("Continue loop")
            sum += x
            print("Current total is ", sum)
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
    shonen = []
    isekai = []
    fantasy = []
    adventure = []
    thriller = []

    while True:
        ans = input("Do you watch ANIME? (yes/no) -->  ").lower()

        if ans == "yes":
            print("What kind of ANIME do you watch or read? -->  ")
            print("1 shonen\n2 isekai\n3 fantasy\n4 adventure\n5 thriller")

        else:
            break    

            choice = int(input("Input -->  "))

            if choice == 1:
                print("SHONEN")
                title = input("Please input the title of the ANIME -->  ")
                shonen.append(title)
                print("List of SHONEN")
                print(shonen)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break

            elif choice == 2:
                print("ISEKAI")
                title = input("Please input the title of the ANIME -->  ")
                isekai.append(title)
                print("List of ISEKAI")
                print(isekai)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break      

            elif choice == 3:
                print("FANTASY")
                title = input("Please input the title of the ANIME -->  ")
                fantasy.append(title)
                print("List of FANTASY")
                print(fantasy)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break   

            elif choice == 4:
                print("ADVENTURE")
                title = input("Please input the title of the ANIME -->  ")
                adventure.append(title)
                print("List of ADVENTURE")
                print(adventure)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break       

            elif choice == 5:
                print("THRILLER")
                title = input("Please input the title of the ANIME -->  ")
                thriller.append(title)
                print("List of THRILLER")
                print(thriller)
                con = input("Do you want to CONTINUE? -->  ").lower()
                if con == "yes":
                    continue
                else:
                    break                  

            else:
                print("INVALID ANSWER.")

def act24():
    route = ["Terminal", "Perez Park", "Pacific Mall"]
    passenger = []
    seats = 6
    fare = 13
    total = 0

    while True:
        print()
        print("sakay:", passenger)
        print(len(passenger), "of", seats, "seats")
        print("1 sakay 2 priority seats 3 Para po! ")
        print("4 baba sa pinto 5 baba sa harap")
        print("6 seat check 7 balikan 8 exit")
        choice = input("Choice: ")
        if choice == "1":
            if len(passenger) == seats:
                print("Puno na!")
            else:
                name = input("Name: ")
                passenger.append(name)
                total = total + fare
                print(name, "boarded at the back. ")

        elif choice == "2":
            if len(passenger) == seats:
                print("puno na!")
            else:
                name = input("Name: ")
                passenger.insert(0, name)
                total = total + fare
                print(name, "took the priority seat.")

        elif choice == "3":
            name = input("who is getting off? ")
            if name in passenger:
                passenger.remove(name)
                print(name, "got off. ingat! ")
            else:
                print(name, "is not on this jeep")

        elif choice == "4":
            if len(passenger) == 0:
                print("the jeep is empty")
            else:
                left = passenger.pop()
                print(left, "got off the door")

        elif choice == "5":
            if len(passenger) == 0:
                print("the jeep is empty")
            else:
                front = passenger.pop(0)
                print(front, "got off the front.")

        elif choice == "6":
            for i in range(len(passenger)):
                print("seat", i+1, passenger[i])

        elif choice == "7":
            route.reverse()
            print("route:", route)

        elif choice == "8":
            print("total fare today:", total)
            break
        else:
            print("Invalid choice.")

def act25():
    def taga_triangle(number):
        for x in range(number, 0, -1):
            for y in range(1, x+1):
                print("*", end=" ")
            print()

    taga_triangle(5)
    taga_triangle(10)

    def sum(x,y):
        return x+y

    print(sum(4,5))

    def box(size):
        for x in range(size+1):
            for y in range(size+1):
                if y == 0 or x == 0 or x == size or y == size:
                    print("*", end=" ")
                else:
                    print(" ", end=" ")
            print()

    box(2)
    box(5)

    def my_myfactorial(number):
        fact = 1
        for x in range(number, 0, -1):
            fact *= x
        return fact

def act26():
    from Activity25 import taga_triangle
    from Activity25 import sum
    from Activity25 import box
    from Activity25 import my_myfactorial
    import os

    while True:
        print("MINI MENU")
        print("SELECT AN OPTION")
        print("1 - Triangle")
        print("2 - Sum")
        print("3 - Box")
        print("4 - Factorial")
        print("5 - Exit")
        choose = int(input("Which option to go??????? "))

        if choose == 1:
            os.system('cls')
            print("TAGA TRIANGLE")
            size = int(input("size ng triangol "))
            taga_triangle(size)
            continue
        elif choose == 2:
            print("SIMPLE SUMMATION")
            num1 = int(input("Number 1 ---> "))
            num2 = int(input("Number 2 ---> "))
            print(f"The sum of {num1} and {num2} is {sum(num1, num2)}")
            continue
        elif choose == 3:
            print("BOX")
            size = int(input("Size ng box --> "))
            box(size)
            continue
        elif choose == 4:
            print("FACTORIAL")
            num = int(input("INPUT ANY NUMBER --> "))
            print(f"The factorial of {num} is {my_myfactorial(num)}")
            continue
        elif choose == 5:
            print("SYSTEM EXIT")
            break
        else:
            print("INVALID CHOICE")
            continue


def cc1():
    star = "\t\t\t\t\t\t\t\t\t\t\t\t\t*"
    star1 = "\n\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*"
    star3 = "\n\t\t\t\t\t\t\t\t\t*\t\t\t\t\t\t\t\t*"
    star4 = "\n\t\t\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t*"
    star5 = "\n\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"
    star6 = "\n\t\t\t*"
    Name = "\t\t\t\t\t\t\t\tHI! My Name is Jet Migs C. Soler"
    star6_2 = "\t\t\t\t\t\t\t\t*"
    star7 = "\n\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t\t*"
    star8 = "\n\t\t\t\t\t\t\t*\t\t\t\t\t\t\t\t\t\t\t\t*"
    star9 = "\n\t\t\t\t\t\t\t\t\t*\t\t\t\t\t\t\t\t*"
    star10 = "\n\t\t\t\t\t\t\t\t\t\t\t*\t\t\t\t*"
    star11 = "\n\t\t\t\t\t\t\t\t\t\t\t\t\t*"
    space = "\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n\n"




    print(space, star, star1, star3, star4, star5, star6, Name, star6_2, star7, star8, star9, star10, star11)

def cc2():
    Money = int(input("input money --->>  "))
    a = 1000
    b = 500
    c = 200
    d = 100
    e = 50
    f = 20
    g = 10
    h = 5
    i = 1
    bal = Money

    print("Balance =", bal)

    print("1000 =", Money//a)
    bal %= a

    print("500 =", bal//b)
    bal %= b

    print("200 =", bal//c)
    bal %= c

    print("100 =", bal//d)
    bal %= d

    print("50 =", bal//e)
    bal %= e

    print("20 =", bal//f)
    bal %= f

    print("10 =", bal//g)
    bal %= g

    print("5 =", bal//h)
    bal %= h

    print("1 =", bal//i)
    bal %= i

def cc3():
    Name = input("Please Input Your Name:  ")
    print("-----------------------------------------------------")
    item_type = input("What is the type of items:  "  )
    print("-----------------------------------------------------")
    fragile = bool(input("is it fragile? True or False?  "  ))
    print("-----------------------------------------------------")
    weight = float(input("How heavy is it?  "  ))
    print("-----------------------------------------------------")
    distance = float(input("How far do it need to travel?  "  ))
    print("-----------------------------------------------------")
    express = eval(input("Is it rushed?  True or False?  "  ))
    print("-----------------------------------------------------")
    international = eval(input("is it international? True or False?  "  ))
    print("-----------------------------------------------------")


    base_cost = (weight * 2.50) + (distance * 0.15)


    # Free Shipping
    if weight <= 2 and distance <= 100 and express == False and international == False:
        print(" Free Shipping  ")
        output = 0

    # International
    elif express == True and international == True:
        print("express and international is applied")
        output = (base_cost * 1.40) + 50

    # Express of Heavy International
    elif express == True or international == True and weight >= 20 and weight <=29.9:
        print("Heavy and Express/International applied") 
        output = (base_cost * 1.20) + 25

    # Oversized
    elif weight >= 30 or distance > 1000:
        print("Oversized package is applied")
        output = base_cost + 30

    else:
        print(" based cost ")
        output = base_cost

    print("Your total amount is", output)

def cc4():
    for x in range(20, 1, -1):
        for y in range(1, x):
            print("*", end=" ")
        print(" ")

    for x in range(1, 6):
        for y in range(1, x):
            print(x, end=" ")
        print(x)

def cc5():
    for x in range(5):
        for y in range(5):
            if x + y == 4 or x == y:
                print("*", end=" ")
            else:
                print(" ", end=" ")
        print()

def cc6():
    code = 1
    size = int(input("size ="))
    for x in range (1,size):
        for y in range (x):
            print(code, end = " ")
            code += 1
        print()

def cc7():
    n = int(input("Enter a number: "))

    for x in range(n):
        d = abs(x - n // 2)
        for y in range(n):
            if y >= d and y <= n - 1 - d and (y - d) % 2 == 0:
                print("*", end="  ")
            else:
                print(" ", end="  ")
        print()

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