import random
a=random.randint(1,100)
n=0
c=0

while(a!=n):
    c+=1
    n= int(input("enter ur guess: "))

    if (n==a):
        print("Congo, u gussed it right!")
        break

    elif(n>a):
        print("Lower no. pls")

    else:
        print("Higher no. pls")

print(f"Chances taken:{c}")