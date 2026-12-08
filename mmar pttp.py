import readline


def mmar():
     
        with open("email logs.txt", "r") as file:
            emails = file.readlines()
            To_mar = input("Enter IDs of emails you want to mark as read with ',' : ").strip().split(",")
    
            found = False
            updated_emails = []
            for email in emails:
                email_details = email.strip().split(",")
                if len(email_details) == 7:
                    email_id = email_details[0]
                    from_email = email_details[2]
                    to_email = email_details[3]
                    Subject = email_details[4]
                    Message = email_details[5]
                    timestamp = email_details[6]

                    if email_id in To_mar and to_email == current_user:
                        email_details[1] = "Read"
                        updated_emails.append(
                            f"{email_id},{email_details[1]},{from_email},{to_email},{Subject},{Message},{timestamp}\n"
                        )
                        found = True
                        continue

                updated_emails.append(email)
    
        if found:
            with open("email logs.txt", "w") as file:
                file.writelines(updated_emails)
            print("Email marked as read.")
        else:
            print("Email not found or you don't have permission to modify it.")

def MEAR():

     with open("email logs.txt", "r") as file:
                emails = file.readlines()

                found = False
                updated_emails = []
                for email in emails:
                 email_details = email.strip().split(",")
                 if len(email_details) == 7:
                    email_id = email_details[0]
                    status = email_details[1]
                    from_email = email_details[2]
                    to_email = email_details[3]
                    Subject = email_details[4]
                    Message = email_details[5]
                    timestamp = email_details[6]
                  
                    if (to_email == current_user):
                     email_details[1] = "Read"
                     updated_emails.append(f"{email_id},{email_details[1]},{from_email},{to_email},{Subject},{Message},{timestamp}\n")
                     found = True
                     continue
                    
                    else:
                     updated_emails.append(email)
    
     if found:
      with open("email logs.txt", "w") as file:
       file.writelines(updated_emails)
       print("Email marked as read.")
     else:
      print("Email not found or you don't have permission to modify it.")                        



def CP():
    with open("users detail.txt", "r") as file:
        users = file.readlines()

    password = input("Enter your password: ").strip()
    old_password_valid = False
    updated_users = []

    for user in users:
        user_details = user.strip().split(",")
        if len(user_details) == 3:
            name, old_password, email_id = user_details

            if email_id == current_user:
                if password != old_password:
                    updated_users.append(user)
                    continue

                old_password_valid = True
                new_password = input("Enter New Password: ").strip()
                cnf_password = input("Confirm New Password: ").strip()

                if not new_password:
                    print("New password cannot be empty.")
                    return
                if new_password != cnf_password:
                    print("Passwords do not match. Password was not changed.")
                    return

                updated_users.append(f"{name},{new_password},{email_id}\n")
                continue

        updated_users.append(user)

    if not old_password_valid:
        print("Password is invalid, Try again!")
        return

    with open("users detail.txt", "w") as file:
        file.writelines(updated_users)
    print("Password changed successfully.")

def DA():

     with open("users detail.txt", "r") as file:
            users = file.readlines()
    
     user_to_delete = input("Enter your password : ").strip()
     found = False
     updated_users = []
     for user in users:
            user_details = user.strip().split(",")
            if len(user_details) == 3:
                
                email_id = user_details[2]
                user_password = user_details[1]
                
                if email_id == current_user and (user_password == user_to_delete):
                    confirmaton = input("type DELETE to confirm deletion").strip()
                    if confirmaton == "DELETE":
                     DUE()
                     found = True
                     continue  # Skip adding this email to the updated list
                    else: 
                        print("deletion cancelled, Try again")

            updated_users.append(user)
                 
     if found:
            with open("users detail.txt", "w") as file:
                file.writelines(updated_users)
                print("User deleted successfully.")
                current_user = None
     else:
                        print("User not found or your password don't matched.")

             
def DUE():

     with open("email logs.txt", "r") as file:
            emails = file.readlines()
     found = False
     updated_emails = []
     for email in emails:
            email_details = email.strip().split(",")
            if len(email_details) == 7:
                email_id = email_details[0]
                status = email_details[1]
                from_email = email_details[2]
                to_email = email_details[3]
                subject = email_details[4]
                message = email_details[5]
                timestamp = email_details[6]
    
                if(from_email == current_user or to_email == current_user):
                    found = True
                    continue  # Skip adding this email to the updated list
                
            updated_emails.append(email) 

     if found:
            with open("email logs.txt", "w") as file:
                file.writelines(updated_emails)
    
