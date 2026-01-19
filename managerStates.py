from passwordManager import PasswordManager
import os 

def clear_console():
    os.system("cls" if os.name == "nt" else "clear")

def pause():
    input("\nPress Enter to continue...")

pm = PasswordManager()
def passwordStates():

 while True:
    print("\n===== PASSWORD MANAGER =====")
    print("1. Add password")
    print("2. View all passwords")
    print("3. Search password")
    print("4. Update password")
    print("5. Delete password")
    print("6. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        service = input("Enter service name: ")
        password = input("Enter password: ")
        pm.add_password(service, password)
        print("Password added.")

    elif choice == "2":
  
        pm.view_all_passwords()
        pause()

    elif choice == "3":
        service = input("Enter service name: ")
        pm.search_password(service)
        pause()

    elif choice == "4":
        service = input("Enter service name: ")
        password = input("Enter new password: ")
        pm.update_password(service, password)

    elif choice == "5":
        service = input("Enter service name: ")
        pm.delete_password(service)
        print("Password deleted.")

    elif choice == "6":
        print("Exiting...")
        break

    else:
        print("Invalid choice.")


 
        
