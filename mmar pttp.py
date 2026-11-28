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
        password = input("Enter your password").strip()

        found = False
        updated_users = []
        for user in users:
            user_details = user.strip().split(",")
            if len(user_details) == 3:
                
                name = user_details[0]
                email_id = user_details[2]
                old_password = user_details[1]

                while True:
                 if password == old_password and (email_id == current_user):

                    new_password = input("Enter New Password: ").strip()
                    cnf_password = input("Confirm New Password: ").strip()

                    if (new_password == cnf_password):
                        user_details[1] = new_password
                        updated_users.append(f"{name},{user_details[1]},{email_id}\n")
                        found = True
                        break
                    elif(new_password != cnf_password):
                        print("new password didn't match the confirm password")
                        continue
                 else:
                  updated_users.append(user)
    if found:
        with open("users detail.txt", "w") as file:
            file.writelines(updated_users)
        print(" Password changed successfully.")
    else:
        print("Your password is invalid , Try Again!.")

