import sqlite3  # sql library
import os  # operations of the system


# Setup operations
def main():
    conn, cursor = create_database()
    try:
        create_tables(cursor)
        conn.commit()
    except sqlite3.Error as e:
        print(e)
    finally:
        conn.close()


# Creating database
def create_database():
    if os.path.exists("students.db"):
        os.remove("students.db")

    conn = sqlite3.connect("student.db")  # connection value
    cursor = conn.cursor()  # cursor value that will make database operations like write, delete, read, update

    return conn, cursor


# Creating Tables
def create_tables(cursor):
    cursor.execute('''
    CREATE TABLE Students(
        id INTEGER PRIMARY KEY,
        name VARCHAR(255) NOT NULL,
        age INTEGER,
        email VARCHAR UNIQUE,
        city VARCHAR)
    ''')


    cursor.execute('''
    CREATE TABLE Courses(
        id INTEGER PRIMARY KEY,
        course name VARCHAR(255) NOT NULL,
        instructor TEXT,
        credits INTEGER)
    ''')

if __name__ == "__main__":
    main()
