import mysql.connector

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="@runCG19051997",
    database="subquery_db"
)

#creating table

# print("database connected")
mycursor = mydb.cursor()    # creating cursor: cursor is used to execute queries and fetch results from the database table or view or stored procedure or function or trigger or event
# quiry = "CREATE TABLE IF NOT EXISTS users (id int AUTO_INCREMENT PRIMARY KEY, name VARCHAR(255) unique, email VARCHAR(255) unique, password VARCHAR(255) unique)"   # if table exists in database:

# mycursor.execute(quiry)   # executing the quiry with cursor.execute() function.

# print("table exists")

#######################################################
#CRUD operations: Create, Read, Update, Delete        #
#######################################################

# try:    # creating table

#     quiry = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"   # inserting data into table

#     mycursor.execute(quiry, ("Tarun", "tarun@.com", "tarun0123")) # executing the quiry with cursor.execute() function. we add tuple of values to execute the quiry and we can add any number of values in tuple."))
#     mydb.commit()

#     print("user added!")
# except mysql.connector.errors.IntegrityError:
#     print("user already !Exists")

# # Read from table
# query = "SELECT * FROM users"
# mycursor.execute(query)
# result = mycursor.fetchall()
# print(result)

# query = "UPDATE users SET name = %s WHERE email = %s"
# mycursor.execute(query, ("Tarun", "tarun@.com"))
# mydb.commit()

# print("user updated!")

class Auth:
    def __init__(self):
        self.connectionobj = mysql.connector.connect(
            host="localhost",
            user="root",
            password="@runCG19051997",
            database="subquery_db"
        )
        self.mycursor = self.connectionobj.cursor()
        
    def signup(self, name, email, password):
        try:
            quiry = "INSERT INTO users (name, email, password) VALUES (%s, %s, %s)"
            self.mycursor.execute(quiry, (name, email, password))
            self.connectionobj.commit()
            print("user added! signup successfull")
        except mysql.connector.errors.IntegrityError:
            print("user already !Exists")
            
    def login(self, email, password):
        query = "SELECT * FROM users WHERE email = %s AND password = %s"
        self.mycursor.execute(query, (email, password))
        current_user = self.mycursor.fetchone()
        if current_user:
            if current_user[3] == password:
                print("login successfull")
            else:
                print("wrong password")
        else:
            print("user not found")
        
auth1=Auth()
#auth1.signup("Tarun", "tarun@.com", "tarun0123")
auth1.login("tarun@.com", "tarun0123")