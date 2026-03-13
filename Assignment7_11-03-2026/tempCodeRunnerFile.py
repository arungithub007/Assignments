# read from table
query = "SELECT * FROM notes"
mycursor.execute(query)
result = mycursor.fetchall()
