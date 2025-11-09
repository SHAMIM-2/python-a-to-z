# def fac(n):
#     if n == 0 or n == 1:
#         return 1
#     else:
#         return n * fac(n - 1)
# num = int(input("enter you number : "))
# print("mot number  = ",fac(num))


# sum = 1 
# for i in range(1,6):
#     sum *= i
# print("mot number ",sum)



# def x ():
#     print("ami valo asi ")
# x() 


import math

a = float(input("enter you number a : "))
b = float(input("enter you number b : "))
c = float(input("enter you number c : "))

d = b**2 - 4*a*c

if d > 0:
    root1 = (-b + math.sqrt(d)) / (2*a)
    root2 = (-b + math.sqrt(d)) / (2*a)
    print(root1,root2)
elif d == 0:
    real_part = -b / (2*a)
    imgaginary_part = math.sqrt(abs(d)) /(2*a)
    print("fghjk")
    print(f"{real_part}+{imgaginary_part} and {real_part}-{imgaginary_part}")