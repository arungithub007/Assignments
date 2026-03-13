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

info1 = Contact()
info1.AddContact("kiaran", "kiaran@.com", "164567890")
# info1.update_contact("Tarun", "tarun@.com")
# info1.delete_contact("tarun@.com")
# info1.view_contact()
# info1.search_contact("karan@.com")

# obj = Contact()
# obj.add_contact("Tarun", "tarun@.com", "1234567890")
# obj.update_contact("Tarun", "tarun@.com")
# obj.delete_contact("tarun@.com")
# obj.view_contact()
# obj.search_contact("tarun@.com")

