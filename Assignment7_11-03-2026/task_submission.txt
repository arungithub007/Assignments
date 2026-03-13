Name: Arun C G
Designation: Devops Engineer

# Final Task Details

# You are required to build the following using Python and MySQL:

#=======================================================================================================================#
# 1. Contact Saver Application

# o Add, update, delete, view, and search contacts

# o Use MySQL for data storage

# o Implement using mysq1-connector-python
#========================================================================================================================#
#ContactApp.py
import mysql.connector

mydatabase = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@runCG19051997",
    database="subquery_db"
)

mycursor = mydatabase.cursor()

# quiry = "CREATE TABLE IF NOT EXISTS contacts (name VARCHAR(255) unique, email VARCHAR(255) unique, phone VARCHAR(255) unique)"

# mycursor.execute(quiry)

# print("table exists")

#########################################################################
#CRUD operations: Create, Read, Update, Delete                        #
#########################################################################

# try:
#     query = "INSERT INTO contacts (name, email, phone) VALUES (%s, %s, %s)"
#     mycursor.execute(query, ("arun", "arun@.com", "1234567890"))
#     mydatabase.commit()
# except mysql.connector.errors.IntegrityError:
#     print("user already exists")

# read from table
# query = "SELECT * FROM contacts"
# mycursor.execute(query)
# result = mycursor.fetchall()
# print(result)

# update from table
# query = "UPDATE contacts SET name = %s WHERE email = %s"
# mycursor.execute(query, ("Tarun", "tarun@.com"))
# mydatabase.commit()
# print("user updated!")

class Contact:
    def __init__(self):                                     # here def __init__(self) is a constructor which is called when an object is created from a class
        self.connectionobj = mysql.connector.connect(       # Here self is a reference to the current instance of the class Contact. wehere connectionobj is an attribute of the class Contact which stores the connection to the database
            host="localhost",
            user="root",
            password="@runCG19051997",
            database="subquery_db"
        )
        self.mycursor = self.connectionobj.cursor()

    def AddContact(self, name, email, phone):
        try:
            query = "INSERT INTO contacts (name, email, phone) VALUES (%s, %s, %s)"
            self.mycursor.execute(query, (name, email, phone))
            self.connectionobj.commit()
        except mysql.connector.errors.IntegrityError:
            print("user already exists")

    def update_contact(self, name, email, phone):
        query = "UPDATE contacts SET name = %s WHERE email = %s AND phone = %s"
        self.mycursor.execute(query, (name, email, phone))
        self.connectionobj.commit()
        print("user updated!")

    def delete_contact(self, email):
        query = "DELETE FROM contacts WHERE email = %s"
        self.mycursor.execute(query, (email,))
        self.connectionobj.commit()
        print("user deleted!")

    def view_contact(self):
        query = "SELECT * FROM contacts"
        self.mycursor.execute(query)
        result = self.mycursor.fetchall()
        print(result)

    def search_contact(self, email):
        query = "SELECT * FROM contacts WHERE email = %s"
        self.mycursor.execute(query, (email,))
        result = self.mycursor.fetchone()
        print(result)
    
    def __del__(self):
        self.connectionobj.close()
        print("connection closed")

#--------------------------------------------------------------------------------

# CLI_for_Contact.py 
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
    

#========================================================================================#
# 2. Notes Saver Application

# o Add, edit, delete, and view notes

# o Store notes securely in MySQL
#========================================================================================#

#Note: for encryption Encryption and secure notes app i have done
#1. pip install cryptography
#2. pip install python-dotenv
 


#NoteApp.py
import os                                      
import mysql.connector
from cryptography.fernet import Fernet

class NoteApp:
    def __init__(self):
        # Connect to MySQL using environment variables (with defaults)
        self.connection = mysql.connector.connect(
            host="localhost",
            user=os.getenv("DB_USER", "root"),
            password=os.getenv("DB_PASSWORD", "@runCG19051997"),
            database="subquery_db"
        )
        self.cursor = self.connection.cursor()

        # Load persistent encryption key from environment
        key = os.getenv("FERNET_KEY")
        if not key:
            raise ValueError("FERNET_KEY environment variable not set")
        self.cipher = Fernet(key.encode())

        # Ensure notes table exists with correct schema
        self.cursor.execute("""
            CREATE TABLE IF NOT EXISTS notes (
                id INT AUTO_INCREMENT PRIMARY KEY,
                title VARCHAR(255) UNIQUE,
                content TEXT NOT NULL,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
            )
        """)
        self.connection.commit()
        print("Table 'notes' ready.")

    def add_note(self, title, content):
        try:
            encrypted_content = self.cipher.encrypt(content.encode()).decode()
            query = "INSERT INTO notes (title, content) VALUES (%s, %s)"
            self.cursor.execute(query, (title, encrypted_content))
            self.connection.commit()
            print("Note added securely!")
        except mysql.connector.errors.IntegrityError:
            print("Note with this title already exists.")

    def edit_note(self, id, title, content):
        encrypted_content = self.cipher.encrypt(content.encode()).decode()
        query = "UPDATE notes SET title = %s, content = %s WHERE id = %s"
        self.cursor.execute(query, (title, encrypted_content, id))
        self.connection.commit()
        print("Note updated securely!")

    def delete_note(self, id):
        query = "DELETE FROM notes WHERE id = %s"
        self.cursor.execute(query, (id,))
        self.connection.commit()
        print("Note deleted!")

    def view_notes(self):
        query = "SELECT id, title, content, created_at, updated_at FROM notes"
        self.cursor.execute(query)
        rows = self.cursor.fetchall()
        for row in rows:
            try:
                decrypted_content = self.cipher.decrypt(row[2].encode()).decode()
            except Exception:
                decrypted_content = "[Invalid or unencrypted content]"
            print(f"ID: {row[0]}, Title: {row[1]}, Content: {decrypted_content}, Created: {row[3]}, Updated: {row[4]}")

    def __del__(self):
        self.cursor.close()
        self.connection.close()

Note:-
#Generated a fernet key in separeate python file
from cryptography.fernet import Fernet
print(Fernet.generate_key().decode())

# set it as a environment variable using powershell
setx FERNET_KEY "your-key-string-here"

# this is done so that we dont have to load the new fernet code again and again

#----------------------------------------------------------------------------------------------------#

#CLI_inputs_note.py
from NoteApp import NoteApp

app = NoteApp()

while True:
    print('''
    Notes Saver Application
    -----------------------
    1. Add Note
    2. Edit Note
    3. Delete Note
    4. View Notes
    0. Exit
    ''')
    choice = input("Enter your choice: ")

    if choice == "0":
        print("Exiting Notes Saver. Goodbye!")
        break

    elif choice == "1":
        title = input("Enter note title: ")
        content = input("Enter note content: ")
        app.add_note(title, content)

    elif choice == "2":
        note_id = input("Enter note ID to edit: ")
        title = input("Enter new title: ")
        content = input("Enter new content: ")
        app.edit_note(note_id, title, content)

    elif choice == "3":
        note_id = input("Enter note ID to delete: ")
        app.delete_note(note_id)

    elif choice == "4":
        app.view_notes()

    else:
        print("Invalid choice, please try again.")


# git repo link: https://github.com/arungithub007/Assignments# 