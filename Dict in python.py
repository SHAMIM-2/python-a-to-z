
dis1     = {
    "name" : "shamim",      ### dict ar akta key sodo akbar e lekha jabe
    "roll" : 56432,         ### dict ar key sodo ( str,int,bool,folt,tuple )  data deoya jabe
    "collage":"saic",       ### dict ar key ar jaygay kono list deoya jabe na
    "list" : ["am","jam","kola","peyara"],
    "tuple" :("shamim",3222,3232.332),  ## dict at potita key ar man lekhar por akta kre koma dite hobe
    344 : 5643

}
print(dis1)
print(type(dis1))
print(dis1["name"])     ## dict ar bhitor key ar ki ase jabotio dekhar jonno age mane vriable ta likhe pore key ar num lekhle e hobe
print(dis1["roll"])
print(dis1["list"])
print(dis1["tuple"])
print(dis1[344])

dis1["name"] = "MD SHANMIM"     ## dict ar ar key ar man ai babe change kora jay

dis1["number"] = 0-1775864466  ## ai babe dict a noton key o ar man add kora hoy
print(dis1["name"])
print(dis1)


        ### amra akhon MT mane khali dict toiri krbo

dis2 ={}
dis2["name1"] = "ES SHAMIM"     ## ai babe dict a noton key o ar man add kora hoy
dis2[776] = 7789
print(dis2)
print(dis2["name1"])
print(dis2[776])



                 ### akhon amra dict ar bitor nesting krbo
        ## akhon amra akta dict ar bitor arekta dict toiri kre nesting krbo

student = {
    "name" : ["shamim","shimul","MD SHAMIM","ES SHAMIM"],
    "Subject" : {
        "bangla" : 89,
        "english" : 99,
        "math" : 66,
        "Subject 2" :{
            "computer" : 4565,
            "graphics" : 4332

        }

    }       ## aita ke e dict ar nesting bole
}
print(student)
print(student["name"])
print(student["Subject"]["bangla"])  ## ai babe amra akta dict ar key ke call kre tar bitorer key ke abar call kre tar man dekhte pari
print(student["Subject"]["Subject 2"]["computer"]) ## aibabe akta dict ar bitor aker ta dict abar arekta dict ar bitor aro akta add kora jay aitake e nesting kora bole
student["Subject"]["Subject 2"]["computer"] = 76543 ## dict ar variable ar nam change krlam
print(student["Subject"]["Subject 2"]["computer"])



                     ## Dict ar all Methods
            ## ( keys , values , items , get , update )
                        ## keys

print(student.keys())  ## amra jodi soro akta dict ar mane key golo dekhte chai ta hole aibabe call krte hobe \ ar key ke call krle sodo mane key e asbe nesting key asbe na
print(list(student.keys()))  ## amta jokhon key ke call kori oii ta jemon thake temon e hoye ay amra jodi amader iccha moto oii key take krte chai ta hole tyoe casting krte hobe
print(len(list(student.keys()))) ## type casting and len der krtalm
print(len(student["name"])) ##  sodo len ber krlam
print(len(student["Subject"]))
print(len(student["Subject"]["Subject 2"]))
print(len(student))

                        ## values

print(student.values())  ##  amra jodi sodo dict ar man golo dekhte chai ta hole aibabe call dite hobe
print(list(student.values()))  ##3 akhon amra dict at valor man ke type casting krlanm

                        ## items

print(student.items())  ## amra jokhon item ke call krbo tokhon dict ar key o ar man doit e tarmenal a dekhabe    \ and potita key o man ke tuple akare dekhay
print(list(student.items()))    ## item sadaronoto tuple akare thake ty amra aitake type casting kre list a kre dilam
print(len(list(student.items())))
ab = (list(student.items()))
print(ab[0])  ## aibabe amta dis ar je kono key o tar man ke dekhte pari tar indext numbe ke call kre
print(ab[1])


                    ## get

print(student["name"])  ## amra sada ronoto kono key ar man axcces korar jonno aibabe code lekhi kinto aibabe code lekhar  somoy jodi key ar nam ta bol hoy ta hole error dekhabe
print(student.get("name"))  ## ## amader key bol hole jate program a error na dekhay tar jonno amra ( get methods ) diye code ta run korabo
print(student.get("dghd"))     ## tokhon boll hoye error na dekhiye None lekha dekhabe


                    ## update

student.update({"county" : "Bangladesh",})  ## dict ar bitor aibae add kota jay key and valus
print(student)
ns = {"foler nam " : "am",
      "name" : "ES SHAMIM"

      }
student.update(ns)    ## abar dict ar bitor aibae add kota jay key and valus
print(student)         ## abar key ar man o change o kora jay


