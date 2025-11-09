# file sadaronoto doi pokar ( 1.text file and 2.binary file)
## Text file golo holo ( txt,docx,log etc)
## Binary file golo holo ( mp4,mov,png,jpeg etc)
## je kono akta file kholar jonno ( OPEN ) methothds bebohar krte hoy
## open tag bebohar korar niyom holo ( a = open("sss","dd") porthom a akta variable baniye rat por soman soman diye open tag dile verket diye file ar adjets dite hobe pore koma diye ki krbo ta dite hobe
## " r " r tag ar kaj holo file a ki ase ra dekha jonno r tag bebohar kora hoy r=reading
## " w " w tag a kaj file kono kiso lekha w tag bebohar korar homo age file a ja silo ta kete jay
## " x " x tag ar kaj holo noton file toiri kora o noton file likha jonno aita bebohar kra hoy n
## " a " a tag ar kaj holo append kora ba add kora a tag bebohar krte file age ja lekha silo ta thakbe e kinto a tag ar fole age lekhar pore noto lekha golo add kora jay
## " b " b tag ar kaj holojokhon binary type kono file a jabo tokhon (b) bebohar krbo
## " t " t tag ar kaj holo jokhon amra text type kiso niye file a kaj krbo tokhon t methods bebohar krbo
## " + " + tag ar kaj holo aksathe doita methods jate ak sathe kaj krte pari ty aita bebohar krbo
## amra jokhon read tag bebohar klri tokhon file thaka poro lekha ta chole ase kinto amra jodi akta akta line dekhte chai mane single line dekhte chai ta hole ( readline ) lekhte hobe
### kono file ke del korar jonno aibabe code likhte hobe
"""import os  ### aibabe code krte hobe kono file katat jonno
os.remove("ami.txt")
"""
"""
with open("ami.txt","r") as num:       ### aibabe file open krte hoy
    a = num.read()                     ## aibabe ( read , writin ) methods bebohar kora hoy
    print(a)
    print(type(a))


def ami ():
    a = open("ami.txt","r")
    ok = a.readline()
    print(ok)
    ok = a.readline()
    print(ok)


ami()


d = open("ami.txt","r+") ## jokhon r+ likhe file khobo tokhon writing ar bitor ja lekhbo file ar porthon a ja lekha thakbe rae jay bose jabe
d.write("sss")
print(d.read())
d.close()
"""













##########################################################
                    # Let's practices
# create a new file "practice .txt" using python . Add the following data in it:
## ANS :
"""
with open("abc.txt","w") as f:
    f = write(ami onek vaask e asi\ndfssfdsfdsfd\nfsdfs")
    print(f)with open("abc.txt","w") as f:
    
"""

# waf that replace all occurrences of "java" with "python" in above file
## ANS :
"""with open("abc.txt", "r") as f:
    data = f.read()
q = data.replace("onek","jjjjjjjjj")   ## aibabe akta akta velor borli kre akrekta belo krte pari ai replace tag ar maddome
print(q)
with open("abc.txt", "r") as f:
    f.write(q)
"""

# search if word " learning " exists in the file or not.
## ANS :
"""
def qe ():
    a = "e"
    with open("abc.txt", "r") as f:
        data = f.read()
        if (data.find(a) != -1): ## kono word ke search  korar jonno ba dekhar jonno aibabe code likhte hobe
            print("ok")
        else:
            print("not ok")
        print(data)
qe()
"""


# waf to find in which line of the does the word "learning " occur first .print-1if word not found
## ANSWER :
"""
def q ():
    line = 1
    c = "asi"

    with open("abc.txt", "r") as f:
        while True:
            b = f.readline()
            if (c in b):
                print(line)
                return
            line += 1
    return -1
print(q())
"""

# form a file containing numbers seperated by comma , print the count of even number
## ANSWER :
def ami ():
    with open ("abc.txt", "r") as f :
        data = f.read()
        print(data)
        num = ""
        for i in range(len(data)):
            if(data[i] == ","):
                print(num)
                num = ""
            else:
                num += data[i]

ami()