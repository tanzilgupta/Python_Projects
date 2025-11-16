import random
'''
1=Snake
-1=Water
0=Gun
'''

comp=random.choice([-1,0,1])
you=input("Enter ur choice:")
dict={"s":1,"w":-1,"g":0}
rDict={1:"Snake",-1:"Water",0:"Gun"}
u=dict[you]

print(f"You choose {rDict[u]}\nComputer choose {rDict[comp]}")

# if(comp==u):
#     print("its a draw")
# else:
#     if(comp==-1 and u==1):     #-2 win (comp-u = -1-1 = -2)
#         print("You win!")
#     elif(comp==-1 and u==0):   #-1 lose
#         print("You Lose!")
#     elif(comp==1 and u==-1):   #2 lose
#         print("You lose!")
#     elif(comp==1 and u==0):    #1 win
#         print("You Win!")
#     elif(comp==0 and u==-1):   #1 win
#         print("You Win!")
#     elif(comp==0 and u==1):    #-1 lose
#         print("You lose!")
#     else:
#         print("Wrong")


#Below logic is written on the basis of the value of (comp-u)
if(comp==u):
    print("Its a draw")
else:
    if((comp-u==-1) or (comp-u)==2):
        print("You lose!")
    else:
        print("You win!")