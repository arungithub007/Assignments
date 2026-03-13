from ContactApp import Contact

info = Contact()

while 1:
    print('''
          1. AddContact
          2. update_Contact
          3. delete_Contact
          4. view_Contact
          5. search_Contact
          0. Exit
          ''')              
    inp = int(input("Enter your choice: "))
    if inp == 0:
        break
    elif inp == 1:
        name = input("Enter your name: ")
        phone = input("Enter your phone number: ")
        email = input("Enter your email: ")
        info.AddContact(name, email, phone)
    elif inp == 2:
        name = input("Enter your name: ")
        email = input("Enter your email: ")
        phone = input("Enter your phone number: ")
        info.update_contact(name, email, phone)
    elif inp == 3:
        email = input("Enter your email: ")
        info.delete_contact(email,)
    elif inp == 4:
        info.view_contact()
    elif inp == 5:
        email = input("Enter your email: ")
        info.search_contact(email,)
    else:
        print("Invalid input")