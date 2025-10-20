import random

print("Rock wins against scissors. ")
print("Scissors win against Ppaer. ")
print("Paper wins against rock. ")
print("ROCK PAPER SCISSORS GAME ! ")
print("1.0 for Rock.\n2.1 for Paper.\n3.2 for Scissors.")

your_choice=int(input("Enter your choice from 0 to 2."))
comp_choice=random.randint(0,2)
print(f"Computer's chose: {comp_choice}")

if your_choice==comp_choice:
    print("It's a tie!")
if your_choice==2 and comp_choice==0:
        print("Alas! You loose!")
elif your_choice>comp_choice:
    print("Congrats! You won!")
if your_choice==0 and comp_choice==2:
    print("Congrats! You won!")
elif your_choice<comp_choice:
    print("Alas! You loose!")
print("Thankyou for playing !")