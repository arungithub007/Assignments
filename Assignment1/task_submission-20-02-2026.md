
> Name = Arun C G
> 
>Designation = Devops 
---
 
 
 # Task 1: Database & MySQL Basics 
 ---
 Objective: Understand database concepts, datatypes, keys, and basic SQL queries.    
---

1. Write short notes on:



       Database:-A database is an organized collection of data that is stored and accessed electronically. It allows for efficient storage, retrieval, and management of data. Databases can be classified into various types based on their structure and usage, such as relational databases (RDBMS) and non-relational databases (NoSQL).



        RDBMS :-Relational Database Management System (RDBMS) is a type of database management system that organizes data into tables with rows and columns. It uses Structured Query Language (SQL) for managing and manipulating the data. RDBMS ensures data integrity and supports relationships between tables, making it suitable for complex applications.



        DBMS (NoSQL) :-NoSQL (Not Only SQL) is a type of database management system that does not use the traditional tabular structure of relational databases. Instead, NoSQL databases can store data in various formats such as key-value pairs, documents, graphs, or wide-column stores. They are designed to handle large volumes of unstructured or semi-structured data and provide high scalability and flexibility.



        MySQL :-MySQL is an open-source relational database management system (RDBMS) that uses SQL for managing and manipulating data. It is widely used for web applications and supports various platforms. MySQL offers features such as data security, scalability, and high performance, making it a popular choice for developers and businesses.



    SQL syntax rules (case-insensitive, semicolon usage):-SQL syntax rules include the following:

          1. SQL is case-insensitive, meaning that keywords can be written in uppercase, lowercase,or a combination of both (e.g., SELECT, select, SeLeCt).
          2. Each SQL statement should end with a semicolon (;) to indicate the end of the statement, especially when executing multiple statements in a batch. However, in some environments, the semicolon may be optional for single statements.
          3. SQL statements should be written in a specific order, such as SELECT, FROM, WHERE, GROUP BY, HAVING, ORDER BY, etc., depending on the operation being performed. 
          4. String literals should be enclosed in single quotes (' ') or double quotes (" ") depending on the database system being used.
          5. Identifiers (such as table names and column names) should follow the naming conventions of the database system, and may need to be enclosed in backticks (` `) or double quotes (" ") if they contain special characters or reserved keywords.
          6. Comments can be added to SQL statements using -- for single-line comments or /* */ for multi-line comments.
          7. Proper indentation and formatting can improve the readability of SQL statements, although it is not required by the syntax rules.
          8. SQL statements should be written in a way that they can be easily understood and maintained by other developers or database administrators.




2. Create a database named training_db.

    To create a database named training_db, you can use the following SQL statement:



      ```sql
      CREATE DATABASE training_db;
      ```



3. Create a table named animals with suitable columns using the following datatypes:

      Numeric (INT / FLOAT)

      String (CHAR / VARCHAR / TEXT)
      
      Boolean
      
      DATE or DATETIME


4. Apply the following:

    &nbsp;  Primary Key

    &nbsp;  Proper datatypes for each column



5. Perform CRUD operations:

    &nbsp;  INSERT at least 5 records

    &nbsp;  SELECT all records

    &nbsp;  UPDATE one record using WHERE clause

    &nbsp;  DELETE one record using WHERE clause



6. Write examples using comparison operators in WHERE clause.

    &nbsp;      Note: Ensure all queries end with ; and follow proper syntax.





```sql
CREATE DATABASE training_db;
DROP TABLE animals;
CREATE TABLE animals (
id INT AUTO_INCREMENT PRIMARY KEY,
name VARCHAR(50) NOT NULL,
species VARCHAR(50) NOT NULL,
age INT,
weight FLOAT,
is_endangered BOOLEAN,
date_added DATE
);

INSERT INTO animals (name, species, age, weight, is_endangered, date_added) VALUES

('Lion', 'Panthera leo', 5, 190.5, TRUE, '2025-01-15'),

('Elephant', 'Loxodonta africana', 10, 6000.0, TRUE, '2025-02-20'),

('Giraffe', 'Giraffa camelopardalis', 7, 800.0, FALSE, '2025-03-10'),

('Zebra', 'Equus zebra', 4, 350.0, FALSE, '2025-04-05'),

('Tiger', 'Panthera tigris', 3, 220.0, TRUE, '2025-05-12');
```


```sql
SELECT FROM animals;

UPDATE animals SET age = 6 WHERE id = 1;
```
| id  | name     | species                | age | weight | is\_endangered | date\_added |
| --- | -------- | ---------------------- | --- | ------ | -------------- | ----------- |
| 1   | Lion     | Panthera leo           | 6   | 190.5  | 1              | 2025-01-15  |
| 2   | Elephant | Loxodonta africana     | 10  | 6000   | 1              | 2025-02-20  |
| 3   | Giraffe  | Giraffa camelopardalis | 7   | 800    | 0              | 2025-03-10  |
| 4   | Zebra    | Equus zebra            | 4   | 350    | 0              | 2025-04-05  |
| 5   | Tiger    | Panthera tigris        | 3   | 220    | 1              | 2025-05-12  |





```sql
DELETE FROM animals WHERE id = 4;
```
| id  | name     | species                | age | weight | is\_endangered | date\_added |
| --- | -------- | ---------------------- | --- | ------ | -------------- | ----------- |
| 1   | Lion     | Panthera leo           | 5   | 190.5  | 1              | 2025-01-15  |
| 2   | Elephant | Loxodonta africana     | 10  | 6000   | 1              | 2025-02-20  |
| 3   | Giraffe  | Giraffa camelopardalis | 7   | 800    | 0              | 2025-03-10  |
| 5   | Tiger    | Panthera tigris        | 3   | 220    | 1              | 2025-05-12  |





```sql
SELECT FROM animals WHERE age > 5;
```
| id  | name     | species                | age | weight | is\_endangered | date\_added |
| --- | -------- | ---------------------- | --- | ------ | -------------- | ----------- |
| 2   | Elephant | Loxodonta africana     | 10  | 6000   | 1              | 2025-02-20  |
| 3   | Giraffe  | Giraffa camelopardalis | 7   | 800    | 0              | 2025-03-10  |




```sql
SELECT FROM animals WHERE is_endangered = TRUE;
```
| id  | name     | species            | age | weight | is\_endangered | date\_added |
| --- | -------- | ------------------ | --- | ------ | -------------- | ----------- |
| 1   | Lion     | Panthera leo       | 5   | 190.5  | 1              | 2025-01-15  |
| 2   | Elephant | Loxodonta africana | 10  | 6000   | 1              | 2025-02-20  |
| 5   | Tiger    | Panthera tigris    | 3   | 220    | 1              | 2025-05-12  |




```sql
SELECT FROM animals WHERE weight < 1000.0;
```
| id  | name    | species                | age | weight | is\_endangered | date\_added |
| --- | ------- | ---------------------- | --- | ------ | -------------- | ----------- |
| 1   | Lion    | Panthera leo           | 5   | 190.5  | 1              | 2025-01-15  |
| 3   | Giraffe | Giraffa camelopardalis | 7   | 800    | 0              | 2025-03-10  |
| 4   | Zebra   | Equus zebra            | 4   | 350    | 0              | 2025-04-05  |
| 5   | Tiger   | Panthera tigris        | 3   | 220    | 1              | 2025-05-12  |

---
---
___ 


# Task 2: Python Fundamentals.
 Objective: Practice Python syntax, variables, datatypes, operators, and execution.
---


1. Write a Python program to demonstrate:

     Printing output using print()

   Single-line and multi-line comments

    Variable declaration and naming rules

\# Printing output using print()
```python
print("Hello, World!")

print("This is a demonstration of Python fundamentals.")
```

```python
# Single-line comment

# This is a single-line comment in Python.

# Multi-line comment

"""

This is a multi-line comment in Python.

It can span multiple lines and is often used for documentation or explanations.

"""

# Variable declaration and naming rules

# Variable names must start with a letter or an underscore, followed by letters, digits, or underscores.

my_variable = 10

another_variable = "Python"

# Variable names are case-sensitive

My_Variable = 20  # This is a different variable from my_variable

print(my_variable)  # Output: 10

print(another_variable)  # Output: Python

print(My_Variable)  # Output: 20   
```


2.  Write programs using the following data types:

     int

    float

    string (including string concatenation)

    boolean
```python
# Using int data type

age = 25

print("Age:", age)

# Using float data type

height = 5.9

print("Height:", height)

# Using string data type and string concatenation

first_name = "John"

last_name = "Doe"

full_name = first_name + " " + last_name

print("Full Name:", full_name)

# Using boolean data type

is_student = True

print("Is Student:", is_student)
```




3. Demonstrate type casting:

&nbsp;   int()
&nbsp;   float()
&nbsp;   str()
&nbsp;   bool()
```python
# Demonstrating type casting

# int() - converts a value to an integer

value = "123"

converted_int = int(value)

print("Converted to int:", converted_int)



# float() - converts a value to a float

value = "45.67"

converted_float = float(value)

print("Converted to float:", converted_float)



# str() - converts a value to a string

value = 123

converted_str = str(value)

print("Converted to string:", converted_str)



# bool() - converts a value to a boolean

value = 0

converted_bool = bool(value)

print("Converted to boolean:", converted_bool)
```


4. Write examples for:
       
        Arithmetic operators
      
        Comparison operators
      
        Logical operators
      
        Assignment operators
        
        Bitwise operators (include explanation for ~n = -(n+1))  

```python
# Arithmetic operators

a = 10

b = 5



print("Addition:", a + b)  # Output: 15

print("Subtraction:", a - b)  # Output: 5

print("Multiplication:", a * b)  # Output: 50

print("Division:", a / b)  # Output: 2.0

print("Modulus:", a % b)  # Output: 0

print("Exponentiation:", a ** b)  # Output: 100000

print("Floor Division:", a // b)  # Output: 2



# Comparison operators

x = 10

y = 20

print("Equal to:", x == y)  # Output: False

print("Not equal to:", x != y)  # Output: True

print("Greater than:", x > y)  # Output: False

print("Less than:", x < y)  # Output: True

print("Greater than or equal to:", x >= y)  # Output: False

print("Less than or equal to:", x <= y)  # Output: True



# Logical operators

p = True

q = False

print("Logical AND:", p and q)  # Output: False

print("Logical OR:", p or q)  # Output: True

print("Logical NOT:", not p)  # Output: False



# Assignment operators

a = 10
print("Initial value of a:", a)     # output: 10
a += 5  # Equivalent to a = a + 5
print("After += 5:", a)             # output: 15
a -= 3  # Equivalent to a = a - 3
print("After -= 3:", a)             # output: 12
a *= 2  # Equivalent to a = a * 2
print("After *= 2:", a)             # output: 24
a /= 4  # Equivalent to a = a / 4
print("After /= 4:", a)             # output: 6.0
a //= 2 # Equivalent to a = a // 2
print("After //= 2:", a)            # output: 3.0
a **= 3 # Equivalent to a = a ** 3
print("After **= 3:", a)            # output: 27.0
a %= 5  # Equivalent to a = a % 5
print("After %= 5:", a)             # output: 2.0


# Bitwise operators

m = 5  # In binary: 0101

n = 3  # In binary: 0011

print("Bitwise AND:", m & n)  # Output: 1 (In binary: 0001)

print("Bitwise OR:", m | n)  # Output: 7 (In binary: 0111)

print("Bitwise XOR:", m ^ n)  # Output: 6 (In binary: 0110)

print("Bitwise NOT of m:", ~m)  # Output: -6 (In binary: 1010, which is -(5+1))
```


# The final output:--

```
PS D:\Stackly Training> python -u "d:\Stackly Training\Python\tempCodeRunnerFile.py"

Hello, World!
This is a demonstration of Python fundamentals.
10
Python
20
Age: 25
Height: 5.9
Full Name: John Doe
Is Student: True
Converted to int: 123
Converted to float: 45.67
Converted to string: 123
Converted to boolean: False
Addition: 15
Subtraction: 5
Multiplication: 50
Division: 2.0
Modulus: 0
Exponentiation: 100000
Floor Division: 2
Equal to: False
Not equal to: True
Greater than: False
Less than: True
Greater than or equal to: False
Less than or equal to: True
Logical AND: False
Logical OR: True
Logical NOT: False
Initial value of a: 10
After += 5: 15
After -= 3: 12
After *= 2: 24
After /= 4: 6.0
After //= 2: 3.0
After **= 3: 27.0
After %= 5: 2.0
Bitwise AND: 1
Bitwise OR: 7
Bitwise XOR: 6
```







