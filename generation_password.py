import random 
import string



while True :
    print("1- only liters")
    print("2- only numbers")
    print("3- mixed")
    choice = int(input("What is you choice: "))
    if choice == 1 :
        password = string.ascii_letters
    elif choice == 2 :
        password = string.digits
    elif choice == 3 :
        password = string.ascii_letters + string.digits + string.punctuation
    long = int(input("How long password should be? : "))
    print(f"Your password is {"".join(random.choices(password , k=long))}")
    again = input("again (y/n)")
    if again != "y":
        break
print("Thank you for using me")
