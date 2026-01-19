import hashlib
from pathlib import Path
import json
from managerStates import passwordStates
class Auth:

    def __init__(self):
        self.users_file = 'users.json'
        self.userPresent=False
        self.__loadUser()
        
    def __hashPassword(self,password):
        return hashlib.sha256(password.encode()).hexdigest()
    def register(self):
        print("---------Registration Process--------------")
        userName=str(input("enter your user name:"))
        password= str(input("enter your password: "))
        print("For securtiy reason we are asking some questions so that you can recover you password when you forgot")
        print("Note: If you are not able to answer the security question you will not be able to recover your password")
        print()
        bestFrndName=str(input("enter you best friend name: "))
        birthPlace=str(input("enter your birth place: "))
        self.__saveUser( userName, password,bestFrndName, birthPlace)

    def __saveUser(self,userName, password,bestFrndName, birthPlace):
            users_data = {
              "userName":userName,
              "password":hashlib.sha256(password.encode()).hexdigest(),
              "bestFrndName":hashlib.sha256(bestFrndName.encode()).hexdigest(),
              "birthPlace":hashlib.sha256(birthPlace.encode()).hexdigest()
            } 
            with open(self.users_file, 'w') as f:
                json.dump(users_data, f, indent=4)
    
    def __loadUser(self):
        if Path(self.users_file).exists():
            self.userPresent=True
            with open(self.users_file, 'r') as f:

                return json.load(f)
        self.register()
        return None
    
    def recoverPassword(self):
        if self.userPresent:
            loaded_user = self.__loadUser()
            if loaded_user:
                userName= str(input("Enter your user name: "))
                bestFrndName = str(input("Enter your best friend name: "))
                birthPlace = str(input("Enter your birth place: "))
                if (hashlib.sha256(bestFrndName.encode()).hexdigest() == loaded_user["bestFrndName"] or
                    hashlib.sha256(birthPlace.encode()).hexdigest() == loaded_user["birthPlace"]):
                    print("Your password is:", loaded_user["password"])
                    newPassword = str(input("Enter your new password: "))
                  
                    self.__saveUser(userName, newPassword, bestFrndName, birthPlace)
                else:
                    print("Incorrect security answers.")
        else:
            print("No user found. Please register first.")

    def login(self):
        loaded_user = self.__loadUser()
        print("------------Login Process-------------")
        if loaded_user:
            userName= str(input("Enter your user name: "))
            password = str(input("Enter your password: "))
            if (userName == loaded_user["userName"] and
                hashlib.sha256(password.encode()).hexdigest() == loaded_user["password"]):
                print("Login successful.")
                passwordStates()
                return True
            else:
                print("Invalid credentials.")
                return False
        return False
    
    def handleStates(self):
    
   
            print("1. Login")
            print("2. Recover Password")
            choice = input("Enter choice: ")
            if choice == "1":
                self.login()
            elif choice == "2":
                self.recoverPassword()
            else:
                print("Invalid choice.")