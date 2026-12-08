
import auth as au
import email_system as es

while True:
    print("================================================")
    print("            ~ OFFLINE EMAIL CLIENT ~            ")
    print("================================================")

    print("1. Register")
    print("2. Login")
    print("3. Exit")  

    choice = input("enter your choice : ")

    if choice == "1":
        au.R_U()
        continue
    elif choice == "2":

        logged_user = au.L()
        
        if logged_user:

            es.current_user = logged_user

            while True:
                print("================================================")
                print("            ~ OFFLINE EMAIL CLIENT ~            ")
                print("================================================")

                print("1. Send Email")
                print("2. View Inbox")
                print("3. View Sent Emails")
                print("4. Search Emails")
                print("5. Delete Email")
                print("6. Mark As Read")
                print("7. Mark All As Read")
                print("8. Change Password")
                print("9. Delete User")
                print("10. Statistic")
                print("11. Logout")

                email_choice = input("Enter your choice: ")

                if email_choice == "1":
                    es.send_email()
                elif email_choice == "2":
                    es.view_inbox()
                elif email_choice == "3":
                    es.view_sent()
                elif email_choice == "4":
                    es.search_emails()
                elif email_choice == "5":
                    es.delete_email()
                elif email_choice == "6":
                    es.MAR()
                elif email_choice == "7":
                    es.MEAR()
                elif email_choice == "8":
                    es.CP()
                elif email_choice == "9":
                    es.DA()
                elif email_choice == "10":
                    es.stat()
                elif email_choice == "11":
                    es.current_user = None
                    print("Logging out...")
                    break
                else:
                    print("Invalid choice. Please try again.")

                    
    elif choice == "3":
        print("Exiting the program. Goodbye!")
        break
    else:
        print("Invalid choice. Please try again.")

