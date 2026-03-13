from AuthApp import Auth

auth = Auth()

while 1:
    print(''' 
    2. signin
    1. Signup
    0. Exit
    ''')                # we are 
    inp = int(input("Enter your choice: "))
    if inp == 0:
        break
    elif inp == 1:
        user = input("Enter your username: ")
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        auth.signup(user, email, password)
    elif inp == 2:
        email = input("Enter your email: ")
        password = input("Enter your password: ")
        auth.login(email, password)
    else:
        print("Invalid input")
