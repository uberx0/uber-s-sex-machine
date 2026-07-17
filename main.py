import os
#UBER'S SEX MACHINE 1.1.3

#region Functions
def auth():
    while True:
        os.system("cls")
        print("""To continue you should authorize yourself.
version=1.1.3
            """)
        #vars
        cUser = 'uberx0'
        cPass = 'xAE666_exandr!'
        User = input("Type username: ")
        Pass = input("Type password: ")

        if User == cUser and Pass == cPass:
            return
        else:
            print("Stupid fag")
            input("Press enter to try again...")

def calc():
    def plus():
        os.system("cls")
        try:
            a = float(input("Type first number: "))
            b = float(input("Type second number: "))
        except ValueError:
            print("dumbass")
            return

        answer = a + b
        print("The answer is ",answer)
        input("Press enter to continue...")

    def substract():
        os.system("cls")
        try:
            a = float(input("Type first number: "))
            b = float(input("Type second number: "))
        except ValueError:
            print("dumbass")
            return

        answer = a - b
        print("The answer is ",answer)
        input("Press enter to continue...")
    
    def multiply():
        os.system("cls")
        try:
            a = float(input("Type first number: "))
            b = float(input("Type second number: "))
        except ValueError:
            print("dumbass")
            return

        answer = a * b
        print("The answer is ",answer)
        input("Press enter to continue...")

    def divide():
        os.system("cls")
        try:
            a = float(input("Type first number: "))
            b = float(input("Type second number: "))
        except ValueError:
            print("dumbass")
            return

        answer = a / b
        print("The answer is ",answer)
        input("Press enter to continue...")

    while True:
        os.system('cls')

        print('''Welcome to the Calculator Section!
            1. +
            2. -
            3. x
            4. /  
            5. Back''')
        choiceCalc = input("\nChoose an option. ")

        if choiceCalc == "1":
            plus()
        elif choiceCalc == "2":
            substract()
        elif choiceCalc == "3":
            multiply()
        elif choiceCalc == "4":
            divide()
        elif choiceCalc == "5":
            return
        else:
            print("Invalid option")
            input("Press enter...")

def quitting():
    os.system('cls')
    print("qutting..")
    raise SystemExit

def error():
    os.system('cls')
    print("type normally faggot")
    input("Press enter...")

def menu():
    while True:
        os.system('cls')
        print("""Welcome to uber's sex machine!
        1. Calculator
        2. Exit""")  

        choice = input("\n Choose an option. ")
        if choice == "1":
            calc()
        elif choice == "2":
            quitting()
        else:
            error()
    
#endregion

auth()
menu()
 