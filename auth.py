from tkinter import messagebox


def R_U():
    name = input("Enter your name : ").strip()
    password = input("Enter your password : ").strip()
    email = input("Enter your email : ").strip().lower()

    try:
        with open("users detail.txt", "r") as file:
            users = file.readlines()
    except FileNotFoundError:
        users = []

    for user in users:
        user_details = user.strip().split(",")
        if len(user_details) == 3:
            _, _, uemail = user_details
            if email == uemail:
                print("Email already exists. Please try again with a different email.")
                return 
            

    with open("users detail.txt", "a") as file:
        file.write(f"{name},{password},{email}\n")
    print("Registration successful! You can now log in with your credentials.")


def L():
    while True:
        email = input("Enter your email : ").strip().lower()
        password = input("Enter your password : ").strip()

        with open("users detail.txt", "r") as file:
            users = file.readlines()

        found = False
        for user in users:
            user_details = user.strip().split(",")
            if len(user_details) == 3:
                # name, password, email = user_details
                name, upassword, uemail = user_details
                if email == uemail and password == upassword:
                    print(f"Welcome back, {name}!")
                    found = True
                    return uemail
                
  
        if not found:
            print("Invalid email or password. Please try again.")
            choice = input("Do you want to try again? (y/n): ").lower()
            if choice == "y":
                continue
            elif choice == "n":
                print("Returning to the main menu.")
                return
            else:
                print("Invalid choice.")
                return
                                 

def loui(email, password):
    
    
            with open("users detail.txt", "r") as file:
                users = file.readlines()
    
            found = False
            for user in users:
                user_details = user.strip().split(",")
                if len(user_details) == 3:
                    # name, password, email = user_details
                    name, upassword, uemail = user_details
                    if email == uemail and password == upassword:
                        found = True
                        return uemail
            else:
                 return None

def Regu(name, password, email):

    
        try:
            with open("users detail.txt", "r") as file:
                users = file.readlines()
        except FileNotFoundError:
            users = []
    
        for user in users:
            user_details = user.strip().split(",")
            if len(user_details) == 3:
                _, _, uemail = user_details
                if email == uemail:
                    messagebox.showinfo(
                        "Invalid Email",
                        "Email already exist , try different email !"
                    )
                    return 
        else:
                    with open("users detail.txt", "a") as file:
                        file.write(f"{name},{password},{email}\n")
                        messagebox.showinfo(
                                    "Registration successful!",
                                    " You can now log in with your credentials"
                                )
        