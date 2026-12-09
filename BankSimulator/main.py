'''
Welcome to Bank Simulator Project!!

1. Account creation
2. Login
3. Help & Feedback
4. Exit

Please choose an option based on what you need to do: 1
---------------------------------------------------------
---------------------------------------------------------
Operation chosen: Account Creation

In order to create an Account for you, please enter below details:
Full Name: Adtya Gupta
Contact number: 9876543210
Email: abc@gmail.com
Address: abc, abc
Age: 20
Security PIN: 1234

Your account is created now, Please note down your account number and remember you Security Pin. 
Account Number: XYZ
---------------------------------------------------------
---------------------------------------------------------
Welcome to Bank Simulator Project!!

1. Account creation
2. Login
3. Help & Feedback
4. Exit

Please choose an option based on what you need to do: 2
---------------------------------------------------------
---------------------------------------------------------
Operation chosen: Login

Please enter you Account number and Security Pin to Login:

Account Number: XYZ
Security Pin: 1235
Logging in....
---------------------------------------------------------
---------------------------------------------------------
Account Dashboard

1. Deposite Money
2. Withdraw money
3. Transfer money
4. Check Account Balance
5. Account Statement
6. Update User details
7. Change PIN
8. Service requests
9. Logout

Please choose an option based on what you need to do: 1
---------------------------------------------------------
---------------------------------------------------------
Operation chosen: Deposite money

Please enter amount to be deposited: 1000
Security pin: 1234

Depositing in your account....

Money is deposited in your account, New balance in the account is: Rs. 2000/-
---------------------------------------------------------
---------------------------------------------------------
Account Dashboard

1. Deposite Money
2. Withdraw money
3. Transfer money
4. Check Account Balance
5. Account Statement
6. Update User details
7. Change PIN
8. Service requests
9. Logout

Please choose an option based on what you need to do: 3
---------------------------------------------------------
---------------------------------------------------------
Operation chosen: Transfer money

Please enter Account number, where money needs to be transfered: ZYX
Amount: 1000
Security PIN: 1234

Transfering to Abhishek...
Transfer complete, new account balance: Rs. 1000/-
---------------------------------------------------------
---------------------------------------------------------
Account Dashboard

1. Deposite Money
2. Withdraw money
3. Transfer money
4. Check Account Balance
5. Account Statement
6. Update User details
7. Change PIN
8. Service requests
9. Logout

Please choose an option based on what you need to do: 5
---------------------------------------------------------
---------------------------------------------------------
Operation chosen: Account Statement

Date            Amount      Transation type       details
----------      ------      ---------------       -------
09-12-2026      1000        Transfer              To Abhishek (ZYX)
09-12-2026      1000        Deposite              -
---------------------------------------------------------
---------------------------------------------------------
Account Dashboard

1. Deposite Money
2. Withdraw money
3. Transfer money
4. Check Account Balance
5. Account Statement
6. Update User details
7. Change PIN
8. Service requests
9. Logout

Please choose an option based on what you need to do: 

'''

def accountCreation():
    print("Account creation will be done here...")
    '''
    Print message
    Take all inputs
    Check for all validations - While True:
    Confirm account creation message
    '''

while True:
    print("Welcome to Bank Simulator Project!!")
    print()
    print("1. Account creation")
    print("2. Login")
    print("3. Help & Feedback")
    print("4. Exit")
    print()
    mainOption = input("Please choose an option based on what you need to do: ")

    if mainOption.isnumeric():
        # Account creation
        if int(mainOption) == 1:
            accountCreation()
        elif int(mainOption) == 2:
            #login()
            pass
    else:
        print("Please enter option from the menu only!")
        continue

