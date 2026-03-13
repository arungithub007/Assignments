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



#=================================================== 
# import mysql.connector

# mydb = mysql.connector.connect(
#     host="localhost",
#     user="root",
#     password="@runCG19051997",
#     database="subquery_db"
# )
# #print("database connected")

# mycursor = mydb.cursor()

# # query = "CREATE TABLE IF NOT EXISTS notes (id INT AUTO_INCREMENT PRIMARY KEY, title VARCHAR(255) UNIQUE, content TEXT NOT NULL)"

# # mycursor.execute(query)

# # query = "TRUNCATE TABLE notes"
# # mycursor.execute(query)
# # print("Table cleared completely!")

# ################################################
# #CRUD operations: Create, Read, Update, Delete #
# ################################################

# # try:
# #     query = "INSERT INTO notes (title, content) VALUES (%s, %s)"
# #     mycursor.execute(query, ("My_First_Note", "This is my first note."))
# #     mydb.commit()
# #     print("note added!")
# # except mysql.connector.errors.IntegrityError:
# #     print("note already exists")

# # # read from table
# # query = "SELECT * FROM notes"
# # mycursor.execute(query)
# # result = mycursor.fetchall()
# # print(result)

# # # update from table
# # query = "UPDATE notes SET title = %s WHERE id = %s"
# # mycursor.execute(query, ("My__Note", 2))  # here 1 is id of note
# # mydb.commit()
# # print("note updated!")


# class Note:
#     def __init__(self):
#         self.connectionobj = mysql.connector.connect(
#             host="localhost",
#             user="root",
#             password="@runCG19051997",
#             database="subquery_db"
#         )
#         self.mycursor = self.connectionobj.cursor()

#     def add_note(self, title, content):
#         try:
#             quiry = "INSERT INTO notes (title, content) VALUES (%s, %s)"
#             self.mycursor.execute(quiry, (title, content))
#             self.connectionobj.commit()
#             print("note added!")
#         except mysql.connector.errors.IntegrityError:
#             print("note already exists")


#     def edit_note(self, id, title, content):
#         query = "UPDATE notes SET title = %s, content = %s WHERE id = %s"
#         self.mycursor.execute(query, (title, content, id))
#         self.connectionobj.commit()
#         print("note updated!")

#     def delete_note(self, id):
#         query = "DELETE FROM notes WHERE id = %s"
#         self.mycursor.execute(query, (id,))
#         self.connectionobj.commit()
#         print("note deleted!")  

#     def view_note(self):
#         query = "SELECT * FROM notes"
#         self.mycursor.execute(query)
#         result = self.mycursor.fetchall()
#         print(result)