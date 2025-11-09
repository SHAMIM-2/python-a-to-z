                 ## List all

"""marks = [33,44,55,66,77,88]
print(type(marks))
print(marks)
print(marks[0])         ## indexcing in list

print(len(marks))       ## len in list

name = (input("enter you name,roll,marks : "))
na = [name]
print(type(na)) ##  type in list

print(marks[1:3]) ### sicing in list
print(marks[0:]) ## jodi amra slicing korar somoy last indest dite bole jai ta hole otometik last porjonto cholr jabe
print(marks[:5]) ## jodi amra slicing korar somoy fast indext dite bole jai ta hole otometik fast porjonto chole jabe
print(marks[-2:-1]) ## negitive slicing in list
"""


### list methods ( append , sort , reverse , insert, remove , pop )
                   ##  APPEND
"""name = ["shamim","shimol","md shamim","es shamim"]
name.append(122) ### append ar kaj holo holo kono kiso ke add kora
print(name)   ### append tag ar maddome kono kiso add krle ta sovar ses a giye add hoy

                ## sort
num = [22,33,1,44,11,66,76]
num.sort()  ## sort ar kaj holo alomelo word ke siriyal moto sajanoke bojay
print(num)
num.sort(reverse=True)  ## sort ar pore revers = True likhle word golo olta babe siliyal moto sajano hoy
print(num)

n = ["do","as","cs","sw"]
n.sort()
print(n)
n.sort(reverse=True)
print(n)

                ### reverse methors

n.reverse()  ###  revesrs tag ar maddome word goloke olta babe lekha hoy
print(n)


                ##  insert methors

a = [33,44,55,66,77,88,99]
a.insert(1,"kjhgfddfg")  ## insert methors ar kaj holo insert tag bebohar kre indext ke mentioan kre noton word add kora hoy
print(a)

                ### remove methors

a.remove(44)  ## remove methors ar kaj holo je word ta krbo oii word ta likhte hobe
print(a)

                ### pop methors

a.pop(0)  ## pop methors ar kaj holo kono word kajte hole se word ar indext number ke call kete hobe
print(a)

                ### clear methors

a.clear()  ## clear tag ar kaj holo poro varible ta e kete deoya, khali kre deoya
print(a)
"""
                ### Let's Practice
 ## WAP to ask the user to enter names of their 3 movie and store them in a list

                        # 1
"""a = str(input("enter you movie name : "))
b = str(input("enter you movie name : "))
c = str(input(" enter you movie name : "))
d = [a,b,c]
print(type(d))
print(d)
  ### othoba
name = []
A = str(input("enter you name : "))
B = str(input("enter you name : "))
C = str(input("enter you name : "))
name.append(A)
name.append(B)
name.append(C)
print(name)
print(type(name))
"""
                        # 2
"""s = [1,3,1]

p = s.copy()
p.reverse()
if(p == s):
    print("yes")
else:
    ("fell")
"""
               ## 3
a = []
b =str(input("name"))
c = str(input("name2"))
d = str(input("name3"))
a.append(b)
a.append(c)
a.append(d)
a.sort()
print(a)

"""
                         ## Tuples a to z

a = (23,45,56,778,87,55)
print(type(a))    ### type in tuple

print(a[2])       ### indexcing in typle

b =()             ### amt tuple in python
print(type(b))

print(a[0 : 4])    ### slicing in tuple
                 ### list ar moto same babe tuple a o slicing kora hoy



                    ## tuple all Methods

                    ### (index , count , )

print(a.index(23)) ### tuple ar modde kono nisdirso kono word ar index number bar kora

print(a.count(23)) ## akta nirdisso word tuple ar modde koy bar ase ta ber korar jonno count tag bebohar krte hoy
"""




                    ## let's Practice

name = ("s","r","d","s")

print(name.count("s"))