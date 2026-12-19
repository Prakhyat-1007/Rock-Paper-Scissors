import random

# task1
# n=input("Enter your choice:")
# items = ['Rock', 'Paper', 'Scissors']
# picked = random.choice(items)
# if n.lower()=="rock":
#     if picked.lower()=="rock":
#         print(f"{n} and {picked}= tie")
#     elif picked.lower()=="paper":
#         print(f"{n} and {picked}= paper")
#     else:
#         print(f"{n} and {picked}= rock")
# elif n.lower()=="paper":
#     if picked.lower()=="paper":
#         print(f"{n} and {picked}= tie")
#     elif picked.lower()=="rock":
#         print(f"{n} and {picked}= paper")
#     else:
#         print(f"{n} and {picked}= scissors")
# else:
#     if picked.lower()=="scissors":
#         print(f"{n} and {picked}= tie")
#     elif picked.lower()=="paper":
#         print(f"{n} and {picked}= scissors")
#     else:
#         print(f"{n} and {picked}= rock")

# task2

Score_me=0
Score_computer=0
P=int(input("How many rounds you wants to play:"))
for x in range(P):
    n=input("Enter your choice:")
    items = ['Rock', 'Paper', 'Scissors']
    picked = random.choice(items)
    if n.lower()=="rock":
        if picked.lower()=="rock":
            print(f"{n} and {picked}= tie")
        elif picked.lower()=="paper":
            print(f"{n} and {picked}= paper")
            Score_computer+=1
        else:
            print(f"{n} and {picked}=rock")
            Score_me+=1
    elif n.lower()=="paper":
        if picked.lower()=="paper":
            print(f"{n} and {picked}= tie")
        elif picked.lower()=="rock":
            print(f"{n} and {picked}= paper")
            Score_me+=1
        else:
            print(f"{n} and {picked}= scissors")
            Score_computer+=1
    elif n.lower()=="scissors":
        if picked.lower()=="scissors":
            print(f"{n} and {picked}= tie")
        elif picked.lower()=="paper":
            print(f"{n} and {picked}= scissors")
            Score_me+=1
        else:
            print(f"{n} and {picked}= rock")
            Score_computer+=1
    else:
        print("Enter a valid options!")
        continue

print("You->",Score_me,end="")
print("Computer->",Score_computer)
if Score_computer>Score_me:
    print("Computer wins!")
else:
    print("You wins!")
