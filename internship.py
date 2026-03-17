class User:
    def __init__(self, name, address, aadhar_no, contact_no, email, password, account_no):
        self.name = name
        self.address = address
        self.aadhar_no = aadhar_no
        self.contact_no = contact_no
        self.email = email
        self.password = password
        self.account_no = account_no

    def __str__(self):
        return f"{self.name}\t{self.address}\t{self.aadhar_no}\t{self.contact_no}\t{self.email}\t{self.password}\t{self.account_no}"


class EliteBank:
    def __init__(self):
        print("\t\t\t\t-----------------  Welcome to Elite Bank ----------------------")
        print("\n===================================================================\n")
        
        self.savings_accounts = []
        self.current_accounts = []
        
    def create_account(self, account_type):
        name = input("Enter Your Full Name: ")
        address = input("Enter Your Address: ")
        aadhar_no = input("Enter Your Aadhar Number: ")
        contact_no = int(input("Enter Your Contact Number: "))
        email = input("Enter Your Email Address: ")
        password = input("Enter Your Password: ")
        account_no = aadhar_no[::-1]  # Generate account number
        
        print("\n\t\t====> Account Created Successfully <====")
        print(f"\t\tYour Account Number: {account_no}")
        print(f"\t\tYour Username: {email}")
        print(f"\t\tYour Password: {password}\n")
        
        user = User(name, address, aadhar_no, contact_no, email, password, account_no)
        if account_type == "savings":
            self.savings_accounts.append(user)
        else:
            self.current_accounts.append(user)
        
    def login(self, account_type):
        email = input("Enter Your Email: ")
        password = input("Enter Your Password: ")
        
        accounts = self.savings_accounts if account_type == "savings" else self.current_accounts
        
        for user in accounts:
            if user.email == email and user.password == password:
                print("\nLogin Successful!")
                balance = 0
                while True:
                    print("\n1. View Account Details")
                    print("2. Deposit Money")
                    print("3. Withdraw Money")
                    print("4. Check Balance")
                    print("5. Logout")
                    choice = int(input("Enter your choice: "))
                    
                    if choice == 1:
                        print("\nAccount Details:")
                        print(user)
                    elif choice == 2:
                        amount = int(input("Enter deposit amount: "))
                        balance += amount
                        print(f"\nDeposited Successfully! New Balance: {balance}")
                    elif choice == 3:
                        amount = int(input("Enter withdrawal amount: "))
                        if balance >= amount:
                            balance -= amount
                            print(f"\nWithdrawn Successfully! Remaining Balance: {balance}")
                        else:
                            print("\nInsufficient Balance!")
                    elif choice == 4:
                        print(f"\nCurrent Balance: {balance}")
                    elif choice == 5:
                        print("\nLogging out...")
                        return
                    else:
                        print("Invalid choice, please try again.")
        
        print("\nLogin Failed! Incorrect credentials.")
        
    def main_menu(self):
        while True:
            print("\n1. Open Savings Account")
            print("2. Open Current Account")
            print("3. Login to Savings Account")
            print("4. Login to Current Account")
            print("5. Exit")
            
            choice = int(input("Enter your choice: "))
            
            if choice == 1:
                self.create_account("savings")
            elif choice == 2:
                self.create_account("current")
            elif choice == 3:
                self.login("savings")
            elif choice == 4:
                self.login("current")
            elif choice == 5:
                print("\nThank you for banking with Elite Bank!")
                break
            else:
                print("Invalid choice, please try again.")


bank = EliteBank()
bank.main_menu()



