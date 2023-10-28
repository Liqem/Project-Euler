'''a^2 + b^2 = c^2 where a + b + c = 1000 
'''
import math

a=0
for a in range(1,1000):
    for b in range (1,1000):
        c = (a**2) + (b**2)
        c= math.sqrt(c)
        if (c+a+b == 1000 and c>b>a and c%1==0):
            print("a,b,c",a,b,c)
            print(a*b*c)
            exit
        else:
            continue

