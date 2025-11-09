                  ##  SET In Python
        ## Set is the collection of the unordered items
        ## Each element in the set must be unique and immutable
        ## set immutible mane oporiborton sil poribotron kora jay na
        ## set a kono key bebohar hoy na dictb ar moto kinto dict ar cinho bebohar hoy
        ## set variable a bitor kono kiso stor krle tar nirdisso kono indext thake na
        ## set ar veriable ar bitor ak e man doi bar lekhle akta man output dekhabe ar arek ta man egnor krbe na dekhabe na

"""name = {1,2,3,4,54, }
print(type(name))
print(name)
roo = {11,11,22,33,33,}
print(roo)
print(len(roo)) ## akhane len ber korar por o dekha jasse je jeta doibar lekhsi oiita akta kre dorse arekta bad diye dise
na = set()## MT va khali set lekhar niym holo aita set likhe berket dile e mt set hoye jabe
print(type(na))
"""
                ## Set al methods
                ## ( add , remove , clear , pop , union , intersection )

                ## ADD methods
NAME = {"SHAMIM","SHIMUL","ES SHAMIM","MD SHAMIM"}
NAME.add("AMI TOMAKE VALOVASI")      ## set a kono kisso add korar jonno amon kre lekhte hoy
print(NAME)

                ## remove methods
NAME.remove("ES SHAMIM")  ## set a kono kiso katar jonno remove tag aibabe bebohar krte hoy
print(NAME)

                ## clear methods
NAME.clear()  ## set a kono veriable ar man mt va khali kre deoyar jnno clear methord ke bebohar krte hoy
print(NAME)

                ## pop methods
name = {"SHAMIM","SHIMUL","ES SHAMIM","MD SHAMIM"}
print(name.pop()) ## set a pop methods ar kaj holo je kono word ke tar eccha moto pop krle kete jay
print(name)

                ## union methods
a = {1,2,3,4}
b = {1,2,3,4,5,6}
print(a.union(b))  ## set a union tag ar kaj holo jokhon union tag bebohar krbo tokhon jodi doita set a man a modde kono mil thake ta hole oii man gola ke akta kre nibe ar baki golo thik theke noton akta ses toiri kre kinto poron ses ar man change kre na

                ## intersection methods
print(a.intersection(b)) ## intersection ar kaj kiso ta union ar moto e kinto  akhane sodo toita set a maje je man golo same thake oii golo e output kre dekhabe intersection

                ## discard methods
a = {1,2,3,4,99}
a.discard(10)       ## discard method diye kono kiso dilate krte gele oii eliment ta josi o na thake tokhon jodi print  kori kono error hobe na ty aita use kora bater
print(a)  








                   ## Let's Practice
## porso 1 =  Store following word meaning in a python dictonary :
## ANS:
Project = {
    "table" : ["a piece of furuiture","list of facts NS FIGURES"],
    "CAT" : "a small animal"

}
print(Project)
print(Project.get("table"))
print(Project.get("CAT"))
print(Project.keys())
print(Project.values())
print(len(Project))



                ## let's Project 2
    ## you are given a list of subject for student . Assume on classroom suubject. How many classrooms are needed by all students .
## ANS :
classroom = {"python","java","C++","python","javaseript","java","python","java","C++","C"}
print(len(classroom))
print(classroom)


            ## Let's project 3
a = {}
a.update({"name" : "shamim"})
b = {
    "nam" : "shimul",
    "roll": 344
}
a.update(b)
print(a)
print(len(a))

c = {}
q = int(input("enter you marks : "))
w = int(input("enter you marks : "))
e = str(input("enter you marks : "))

c.update({"hjk":q})
c.update({"frghj":w})
c.update({"sdfggf":e})

print(c)