
current_user = None
from datetime import datetime
from re import I

def send_email():

    highest_id = 0

    with open("email logs.txt", "r") as file:
            emails = file.readlines()
            for email in emails:
                    email_details = email.strip().split(",") 
                    current_id = int(email_details[0])
                    if current_id > highest_id:
                     highest_id = current_id


    with open("users detail.txt", "r") as file:
        users = file.readlines()
        recipient_email = input("Enter the recipient's email: ").strip().lower()
        recipient_found = False
        for user in users:
            user_details = user.strip().split(",")
            if len(user_details) == 3:
                _, _, email = user_details
            
                if email == current_user:
                        print("You cannot send an email to yourself. Please enter a different recipient email.")
                        return
                elif email == recipient_email:
                        recipient_found = True
                        break
        if not recipient_found:
         print("Recipient email not found. Please check the email address and try again.")
         return
    
    Subject = input("Enter the subject of the email:")
    Message = input("Enter the message:")
    timestamp = datetime.now().strftime("%d-%m-%Y %I:%M %p")
    status = "Unread"

    print(f"Email sent successfully! to {recipient_email}")
    
    with open("email logs.txt", "a") as file:
        file.write(f"{highest_id + 1},{status},{current_user},{recipient_email},{Subject},{Message},{timestamp}\n")


def view_inbox():

    with open("email logs.txt", "r") as file:
        emails = file.readlines()
    found = False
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
            if to_email == current_user:
                found = True
                print("Email ID:", email_id)
                print("Status:", status)
                print("From:", from_email)
                print("Subject:", subject)
                print("Message:", message)
                print("Timestamp:", timestamp)
                print("------------------------")

    if not found:
        print("No emails found in your inbox.")

def view_sent():
    
    with open("email logs.txt", "r") as file:
        emails = file.readlines()
        found = False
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

        if from_email == current_user:
                print("Email ID:", email_id)
                print("Status:", status)
                print("To:", to_email)
                print("Subject:", subject)
                print("Message:", message)
                print("Timestamp:", timestamp)
                print("------------------------")
                found = True
    if not found:
        print("No sent emails found.")


def search_emails():
    search_term = input("Enter the search term: ")
    found = False
    with open("email logs.txt", "r") as file:
        emails = file.readlines()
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

        if (from_email == current_user or to_email == current_user) and (search_term.lower() in subject.lower() or search_term.lower() in message.lower()):
                print("Email ID:", email_id)
                print("Status:", status)
                print("From:", from_email)
                print("To:", to_email)
                print("Subject:", subject)
                print("Message:", message)
                print("Timestamp:", timestamp)
                print("------------------------")
                found = True
    if not found:
        print("No emails found matching the search term.")

def delete_email():
    with open("email logs.txt", "r") as file:
        emails = file.readlines()

    email_to_delete = input("Enter the Email ID of the email you want to delete: ").strip()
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

            if email_id == email_to_delete and (from_email == current_user or to_email == current_user):
                found = True
                continue  # Skip adding this email to the updated list
            else:
                updated_emails.append(email)

    if found:
        with open("email logs.txt", "w") as file:
            file.writelines(updated_emails)
        print("Email deleted successfully.")
    else:
        print("Email not found or you don't have permission to delete it.")  

def MAR():

    
    with open("email logs.txt", "r") as file:
        emails = file.readlines()
        To_mar = input("Enter ID of email you want to mark as read: ")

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
    
                if email_id == To_mar and (to_email == current_user):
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

            
            password_change = False

            updated_users = []
            for user in users:
                user_details = user.strip().split(",")
                if len(user_details) == 3:
                    
                    name = user_details[0]
                    email_id = user_details[2]
                    old_password = user_details[1]
    
                    if(email_id == current_user): 
                     if password == old_password: 
                       while True:
                        new_password = input("Enter New Password: ").strip()
                        cnf_password = input("Confirm New Password: ").strip()
    
                        if (new_password == cnf_password):
                            user_details[1] = new_password
                            updated_users.append(f"{name},{user_details[1]},{email_id}\n")
                            password_change = True
                            break
                        else:
                            print("New password doesn't match , try again!")
                            continue
                     else:
                      print("Password Invalid")
                     continue

                updated_users.append(user)
                
        if password_change:
            with open("users detail.txt", "w") as file:
             file.writelines(updated_users)
             print(" Password changed successfully.")

def DA():
    global current_user

    with open("users detail.txt", "r") as file:
        users = file.readlines()

    user_to_delete = input("Enter your password: ").strip()
    password_verified = False
    updated_users = []

    for user in users:
        user_details = user.strip().split(",")
        if len(user_details) == 3:
            email_id = user_details[2]
            user_password = user_details[1]

            if email_id == current_user:
                if user_password != user_to_delete:
                    updated_users.append(user)
                    continue

                password_verified = True
                confirmation = input("Type DELETE to confirm deletion: ").strip()
                if confirmation != "DELETE":
                    print("Deletion cancelled. Try again.")
                    updated_users.append(user)
                    continue

                DUE()
                continue

        updated_users.append(user)

    if password_verified and confirmation == "DELETE":
        with open("users detail.txt", "w") as file:
            file.writelines(updated_users)
        print("User deleted successfully.")
        current_user = None
        return True

    if not password_verified:
        print("User not found or password didn't match.")
    return False


def DUE():
    with open("email logs.txt", "r") as file:
        emails = file.readlines()

    deleted_count = 0
    updated_emails = []

    for email in emails:
        email_details = email.strip().split(",")
        if len(email_details) == 7:
            from_email = email_details[2]
            to_email = email_details[3]

            if from_email == current_user or to_email == current_user:
                deleted_count += 1
                continue

        updated_emails.append(email)

    with open("email logs.txt", "w") as file:
        file.writelines(updated_emails)

    return deleted_count
            
def stat():
  
 
    Inbox_count = 0
    Sent_count = 0
    Read_count = 0
    Unread_count = 0

    with open("email logs.txt", "r") as file:
        emails = file.readlines()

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

                if to_email == current_user:
                    Inbox_count += 1
                if from_email == current_user:
                    Sent_count += 1
                if status == "Read" and to_email == current_user:
                    Read_count += 1
                if status == "Unread" and to_email == current_user:
                    Unread_count += 1

                Total_Emails = Read_count + Unread_count
    print("==============statistic==============")
    print("   ")
    print(f"Total Emails: {Total_Emails}")
    print("   ")
    print(f"Sent Emails: {Sent_count}")
    print("   ")
    print(f"Received Emails: {Inbox_count}")
    print("   ")
    print(f"Read Emails: {Read_count}")
    print("   ")
    print(f"Unread Emails: {Unread_count}")
    print("   ")
    print("=====================================")