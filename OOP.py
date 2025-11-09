## del b1.name aibabe code likhe variable dilete kora jabe
## del b1 aibabe full object ta e dilete kora jabe


"""
class Student:

    def __init__(self,fullname,marks):
        self.name = fullname
        self.marks =marks
        print("adding new student in database")



s1 = Student("shamim",[12,32,423]) ## this is object
print(s1.name,s1.marks)
s2 = Student("hacker",324)
print(s2.name,s2.marks)
"""









##########################################################
                    # Let's practice

# Creat student class that take name and marks of 3 subjects as arguments in constructor; Then create a method to print the average.
## ANSWER :
"""
class Student :
    def __init__(self,name,marks):
        self.name =name
        self.marks =marks
    def average (self):
        a = 0
        for valu in self.marks:
            a += valu
        print(self.name, a / 3)

s1 =Student("shamim",[20+30+20])
print(f"amar name holo : {s1.name}"   ,f"amar mot number holo :{s1.marks} ", f"average man holo : {s1.average()}")
s1.average()
s1.name = "hacker"  ## aiabe nam , nambae all change kora jay
print(s1.name)
"""

"""
class ok :
    @staticmethod ## starting methods aibabe bebohar ba likhte hoy
    def print_hello (): ## aikhane self na lekhle erro hobe ty amra jate erro na hoy ty class a niche starting method use krbo
        print("hello")
    print_hello()
"""




# 2 create Account class whit 2 attribibutes - balane ans account no. creat methods for debit,credit and print the balance.
## ANSWER :
"""
class Bank :
    def __init__(self,account,balance):
        self.acc_number = account
        self.balances = balance
     ## debit method
    def debit (self,amount):
        self.balances -= amount
        print(amount)
        print("total balalnce :",self.balances)
    ##credit method
    def credit (self,amount):
        self.balances += amount
        print(amount)
        print("total balalnce :", self.balances)
    def get_balance (self):
        return self.balances


b1 = Bank("4fd4f45",10000)
b1.debit(1000)
b1.credit(5000)
"""



"""
class Bank :
    Bank_name = "Bangladesh bank ltm"

    def __init__(self,acc,balance):
        self.account = acc
        self.account_balance = balance
    def debit (self,amount):
        self.account_balance -= amount
        print(amount)
        print("total balance : ",self.account_balance)
    def credit (self,amount):
        self.account_balance += amount
        print(amount)
        print(f"Total amount : {self.account_balance}")
    def get_balance(self):
        return self.account_balance



b1 = Bank("a2b3c4",1000)

b1.debit(5000)
b1.credit(32424)
"""

"""
class Student :
    def __init__(self,name,number):
        self.name = name
        self.number = number
s1 = Student("Hacker",1775864466)
print(s1.name)
print(s1.number)
s2 = Student("hgfd",654)
print(s2.name)
#del s1.name   ## aita holo  delate korar methods
print(s1.name)
#del s1     aibabe dilete krte hobe
print(s1.name)
print(s1.number)
"""

"""
class Student :
    def __init__(self,name):
        self.name = name
s1 = Student("shamim")
print(s1.name)
#del s1                       aibabe del methods kaj kre
print(s1)
"""


"""
class Account :
    def __init__(self,acc_id,acc_pass):
        self.acc_id = acc_id
        self.__acc_pass = acc_pass  ## amra jodi kono variable ke private krte chai ta hole tar age __ andarscor dite hoibe doita
    def recover_pass (self):
        print(self.__acc_pass)


a1 = Account("r4d5v6n78",23456)
print(a1.recover_pass())
"""
"""
class Person :
    __name = "shamim"

    def __hello(salf):
        print("hello person")
    def wlc (salf):
        salf.__hello()

p1 = Person()
print(p1.wlc)
"""
"""
class Car :
    color = "red"
    @staticmethod   ### jokhon amra self bebohar na krte chai tokhon jate doso object sara print korte pari ty @starting methods bebohar krte hobe
    def start ():
        print("car starting..")

    @staticmethod
    def stop ():
        print("car stop..")

class Toyota_cer (Car):  ## aibabe akta class ar bitor sara object arker ta class a inputkrte pari
    def __init__(self,name,):
        self.name = name

class Fortune (Toyota_cer):
    def __init__(self,type):
        self.type = type

c1 = Fortune('lemborgeni')
c1.start()   ## print nakre aibabbe o  call kora jabe object ke
print(c1.color)

"""


"""
 ### aibabe o akta class arek ta class ar bitor inputba krte pari 
class a :
    bar1 = "hello world"
class b :
    bar2 = "welcome to world"
class c:
    bar3 = "i am hacker "
class d (a,b,c):
    bar4 = "ok good by"
x = d()
print(x.bar1)
print(x.bar2)
print(x.bar3)
print(x.bar4)
"""



"""
             ## akhon amra super methods ar kaj sikhbo
class Car:
    def __init__(self,type):
        self.type = type

    @staticmethod
    def start ():
        print("Car started..")

    @staticmethod
    def stop ():
        print("car stop")
class Toyota (Car):
    def __init__(self,name):
        super().__init__(type)
        self.name = name
        super().start()   ## aibabe super method kaj kre 
        ## amra opre thaka type beriable ta niche print fungtion ar sadaronoto print krte parbo na aita print korar jonno Toyota class type variable take call krte hobe super methods ar maddome


c1 = Toyota("ferari")
print(c1.name)
"""
"""
class A:
    ver = ("welcom to class a ")
class B:
    verb = ("welcome to class b ")
class C:
    verc = ("welcome to class c ")
class D (A,B,C):
    def __init__(self,name):
     
        self.name = name
x = D("shamim")
print(x.name)
print(x.ver)
print(x.verc)
print(x.verb)
"""

"""
class Cer :
    def __init__(self,num):
        self.abc = num
    @staticmethod
    def start ():
        print("car started..")
    @staticmethod
    def stop ():
        print("car stopped..")
class toyota (Cer):
    def __init__(self,name):

        self.name = name
        super().start()
t1 = toyota("dsds")
print(t1.name)
"""

##################################################
   #"""AKHON AMRA class  methods ar kaj krbo"""

"""
class Person:
    name = "HACKER"

    #def change_name (self,name):
     #   self.__class__.name = "MONSTAR"  ## aibabe o cg=hange kora jay object
    @classmethod
    def change_name(cls,name):  ## abar aibabe o change kora jay
        cls.name = name
p1 = Person()
p1.change_name("sdfghj")
print(p1.name)
"""
"""
class Student :
    def __init__(self,bangla,english,math):
        self.bangla = bangla
        self.english = english
        self.math = math
    @property   ## aibabe code krle kono methmetics korara somoy sonkha bol hole sohoje e change kora jay
    def persentic (self):
        return str((self.bangla + self.english +self.math )/3) +"%"


stu1 = Student(13,23,99)
print(stu1.persentic)
stu1.math=89
print(stu1.persentic)
"""



###########  polimorphism in python  ###################

class complex :
    def __init__(self,real,img):
        self.real = real
        self.img = img
    def shownumber (self):
        print(self.real,"i +", self.img,"j")
    def add (self,num2):
        newreal = self.real + num2.real
        newimg = self.img + num2.img
        return complex(newreal ,newimg)
c1 = complex(2,5)
c1.shownumber()

c2 = complex(4,7)
c2.shownumber()


c3 =c1.add(c2)
c3.shownumber()