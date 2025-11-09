        ## loop sadaronto 2 porkar jemon : ( while loop and for loop )

"""while True :
    print("hello word ")"""  ## aibabe while loop bebohar krle sar jibon cholte e thakbe bondo hobe na print hoya ty amon code likha theke e valo



                    ## let's Practice
""""## print numbers from 1 to 100
## ANS :

num = int(input(" enter you number : "))
while num <= 100 :
    print(" i am a succes",num)
    num += 1

                    ## let's Practice 2
## print number from 100 to 1
## ANS :

num1 = int(input("enter your number : "))
while num1 >= 1:
    print("ok ",num1)
    num1 -= 1

                    ## Let's practice 3
## print the multiplication table of a number n .
## ANS :

num2 = int(input("enter you number : "))
n = 3
while num2 <= 10 :
    print( "3 ar namta onosare run hobe : ",n * num2)
    num2 += 1
print("my priject is succes")


                    ## let's Practice

## ANS :

num3 = [11,22,33,44,55,66,77,88,99]
i = 0
while i < len(num3):
    print(num3[i])
    i += 1


um3 = [11,22,33,44,55,66,77,88,99]
a = 0
c = 55
for j in um3:
    if(um3 == c):
        print("ok",a)
    a += 1

    """









                    ## whlie loop in python

"""a = 1
while a <= 100:       ## amra akta jinis amader joto bar eccha toto bar print korate pari at loop methods ar maddome
    print("it's ok ",a)
    a += 1
print(a)

i = 1
while i <= 5: ## siriyal moto jaoyar jonno 
    print(i)
    i += 1

j = 5
while j >= 1 :      ## OLTA BABE JAOYAR JONNO
    print(j)
    j -= 1

"""


                        # LET'S PRACTICE
# 1) PRINTi NUMBER FROM 1 TO 100
## ANS :
"""a = 1
while a <= 100 :
    print("succes",a)
    a +=1
    """

# 2) print number from 100 to 1
## ANS :
"""
b = 100
while b >= 1:
    print("succes",b)
    b -= 1
"""

# 3) print the multiplication table of a number n
## ai code ar maddome amra je kono word ar gonene namta bar krte pari
## ANS :
"""
a = int(input("enter you number : "))
n = 4
while a <= 10:
    print(f"my project is succes :{ n * a }")
    a = a +1
    """

# 4) print the elements of the follwing list using a loop
## ANS :
"""
A = [21,32,34,54,65,76,78]
b = 0
while b < len(A):
    print("succes ",A[b])
    b += 1
"""

# 5) Search for a number x in this tuple using loop
## ANS :
"""a = (11,22,33,44,55,66,77,88,99,55)
x = 55
b = 0
while b < len(a):
    if(a[b] == x):
        print("mach now",b)
    print(a[b])
    b += 1
"""

################# while loop ar modde doita methods holo ( break and continue)

"""a = 1
while a <= 5 :
    print("ok",a)
    if(a == 3):
        break ## amra jokhon loop kri tokhon jodi loop korar mar khan theke ber hote chai ta hole break tag bebohar krte hobe ta hole porer loop golo ar hobe na
    a += 1
        ################################################
v = 0
while v <= 17:
    if(v == 10):

        v += 1
        continue  ## aita break tag ar biporit 

    print(v)
    v += 1
"""


### while loop a doita methor ase akta holo ( brack and countinio)











###########################################################
############# PASS setment is python ###################
# PASS stetment ar kaj holo jokhon amra akta loop banai tokhon jodi loop ta poro pori kaj na korate chai ta hole pass bebohar kre error theke bachte pari

"""for a in range(1,11):
    pass
"""
###########################################################
##########################################################







































                ## For loop in python ##

"""
# 1) Loops are user for sequential traversal . For traversing list,string

name = [ "shamim","shimul","hacker","es"]
for ami in name:
    print(ami)
print("ok ")

# 2) Loops are user for sequential traversal . For traversing tuple,string

nam = [ "shamim","shimul","hacker","es"]
for mi in nam:
    print(mi)
print("ok ")

# 3) Loops are user for sequential traversal . For traversing string

NAME = "amivalo asi"
for a in NAME:
    print(a)
"""


                    ## let's Oractice
"""
# 1) Print the elements of the folowing list using a loop :
## ANS :

num = [11,22,33,44,55,66,77,88,99]
for a in num:
    print(a)
print("sucses")
b = 0


while b < len(num):
    if(num[b] == 66):
        b += 1
    print(num[b])
    b += 1


# 2) Search for a number x in this tuple using loop :
## ANS :

number = (1,4,9,16,25,49,64,81,100)
for a in number:
    if(a == 25):
        print("gd",a)
    print(a)


numbe = (1,4,9,16,25,49,64,81,100)
j = 0
for e in numbe :
    if (e == 49):
        print("mach",numbe[j])

    print(numbe[j])
    j += 1
"""


            ## for and while loop a range fantion
    ## range fangtion lekhar 3 ta niyom ase ta holo ( start, stop , step)

"""a = range(9)
for a in a:
    print(a)

b = range(10)
c = 0
while c < len(b):
    print(b[c])
    c += 1
    
    """



"""for a in range(12): ## akta man lekha mane stop
    print(a)
for b in range(1,10): ## doita man lekha mane (start , stop)
    print(b)

for c in range(1,100,2): ## tinta man deoya mane ( start , stop , step)
    print(c)
"""


                ## let's Practice

# 1) print the element of the following list using a loop:
## ANS :
"""for a in range(1,101):
    print(a)
   """
# 2) print number from 100 to 1 :
## ANS :
"""for b in range(100,0,-1):
    print(b)
"""
# 3) print the multiplication table of a number n .
## ANS :
"""n = int(input("inter you number : "))
for a in range(1,11):
    print(f"ans is : {a * n}")
"""

# 4) WAP to find the sum of first n numbers . ( using while )
## ANS :
n = 7
sum = 0
a = 1
while a <= n :
    sum += a
    a += 1
print("ans is a :",sum)