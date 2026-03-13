try:
    query = "INSERT INTO contacts (name, email, phone) VALUES (%s, %s, %s)"
    mycursor.execute(query, ("arun", "arun@.com", "1234567890"))
    mydatabase.commit()
except mysql.connector.errors.IntegrityError:
  