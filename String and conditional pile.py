## str ar a to z niche kora holo

"""
str1 = "this is a str"          ## line a tab bebohar korar jonno \t beboar krte hobe
str2 = " amar nam shamim  "     ## line brack korar jonno  \n bebohar korte hobe
str3 = "amar collage ar nam uskc . \n aita polash thanar \t ontor bokto"
print(str3)
## akhon amra python a concatenation kora sikhbo
## doi ta str ke jog krle jeta paoya jay take concatenation bole
print(str1+str2)
## akhon amra str ar len bar kora sikhbo
name = ("shamim")
print(len(name))
number ="dfghghnhn"
num1 =int(len(number))
print(int(num1))
A = name + "   " +number
print(len(A))
## akhon amra str a indexing kora sikhbo
nam = "shamim ","shimul ","chadni","es"
nam1 = nam[1]
print(nam1)
print(len(nam1))
NAM = "shamimshimul chadnies"
print(NAM[7])
## akhon amra str a slicing kora sikhbo
NAM1 = "shamimshimul chadnies"
print(NAM1[1:9])        ## ake e bole slicing str
print(NAM1[2:12])
print(NAM1[4:len(NAM1)]) ## jokhon amra last indext porjonto slicing krte chai tokhon amta len diye o krte parbo
print(NAM1[9:len(NAM1)])
print(NAM1[ : 3])
print(NAM1[0 : ])
### akhon amra NEgative indexcing kora sikhbo
kj = "lkjhgjhgf"
k = kj[-6 :-3]
print(k)"""



### String Functions
## Function golo holo ( endswith , capitalize , replace , find , count )

"""
NAM = "shamimshimul chadnies"
print(NAM.endswith("hh"))### endswith ar kaj holo str ses ar word take cinhito kre
print(NAM.endswith("es"))

print(NAM.capitalize()) ### Caoitalize ar kaj holo first word ke boro hater kora

print(NAM.replace("s","8"))### replace ar kaj holo agr word tar jaygay noton word bosano

print(NAM.find("i"))## find tag ar bitor kono word input krle tar indext ber kre dey

print(NAM.count("i"))## str ar maje akta word koto bar ase ta bar kora count tag ar kaj
"""

####   Lest Practice

"""name = str(input("enter you name : "))### WAP TO INPUT USERS FIRST NAME AND PRINT ITS LEN
print(len(name))
NAME = str(input(" enter you name : "))### WAP TO FIND THE OCCURENCE OF 'S' IN A STR
print(NAME.count("s"))
"""
















###  Condditional Statements


"""light = str(input("enter you color : "))

if(light == "red"):
    print("stop")
elif(light == "green"):
    print("go go ")
elif(light == "yellow"):
    print("look now")
else:
    print("light is broken")"""

        ## conditain ar secound project

"""age = int(input("enter you age :"))

if(age >= 18):
    print("vot dite paro")
elif(age < 18):
    print("can not vot ")
"""
        ## conditainal ar theard project

"""marks = int(input("enter you marks : "))

if(marks >= 90 ):
    print("grads is A+")
elif(marks > 90 and marks <= 80):
    print("gread is B")
elif(marks > 80 and marks <= 70):
    print("gread is C")
elif(marks >70 and marks <=60):
    print("gread is D ")
elif(marks > 60):
    print("gread is fell")"""


### conditional ar 4 nuber project

"""number1 = int(input("ennter you number : "))
number2 = int(input("enter you number : "))
number3= int(input("enter you number :"))

if(number1 > number2 and number1 > number3):
    print("number1 is geates")
elif(number2 > number1 and number2 > number3):
    print("number2 is greatest")
elif(number3 > number1 and number3 > 2):
    print("numbet3 is greatest")"""

         ## conditianal project 5

"""number = int(input("enter you number : "))
if (number % 2 ):
    print("odd number ")
else:
    print("even number ")"""


##   conditaonal ar porject 6

"""import math
def triagle_area():
        a=float(input("Enter First Arm="))
        b=float(input("Enter Second Arm="))
        c=float(input("Enter Third Arm="))
        if(a+b)>c and (b+c)>a and (a+c)>b:
            s=(a+b+c)/2
            area=math.sqrt(s*(s-a)*(s-b)*(s-c))
            print("triangle Area=",area)

        else:
            print("Triangle is not possible")
triagle_area()"""


        ## copnditianal ar 7

"""number = int(input("enter number : "))

if (number >= 90):
    print("A")
elif(number >= 80 and number <90):
    print("b")
elif(number >= 70 and number <80):
    print("c")
else:
    print("d")
print(f"places chack now your exam marks : {number}")
"""

            ## copnditianal ar 8
        ## nesting in if tag
"""age = int(input("enter you age : "))
if (age >= 30  ):
    if(age >= 80):
        print("cannot dribe")
    else:
        print("can drive")
else:
    print("cannot drive")"""



        ### Lest Practice 1

"""num = int(input("enter you number :"))
if(num % 2):
    print("odd number ")
else:
    print("even number ")
"""

         ### Lest Practice 2


"""number1 = int(input("enter you number : "))
number2 = int(input("enter you number : "))
number3 = int(input("enter you number : "))

if (number1 > number2 and number1 > number3):
    print("NUMBER 'A' is bis number")
elif(number2 > number1 and number2 > number3):
    print("NUMBER 'B' is big  number ")
else:
    print("NUMBER 'C' is big number ")
"""


            ### Lest Practice 3


# num = int(input("enter you number : "))

# if (num % 7 == 0):
#     print("multiple of 7")
# else:
#     print("not multiple")




                            #  str in python 