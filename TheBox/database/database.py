import email
import sqlite3 

def connect_db():
    conn = sqlite3.connect("TheHox.db")
    curr = conn.cursor()

    curr.execute(""" CREATE TABLE IF NOT EXISTS users(
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE,
            password TEXT,name TEXT, phone TEXT, email TEXT
        ) """)
    
    curr.execute(""" CREATE TABLE IF NOT EXISTS people(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    phone TEXT,
    email TEXT )""")

    curr.execute("""
            CREATE TABLE IF NOT EXISTS files(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    filename TEXT,
    filepath TEXT,
    filetype TEXT
                )""")


    
    conn.commit()
    return conn



def register_user(username,password,name,phone,email):
    try : 
        conn = connect_db()
        curr = conn.cursor()

        curr.execute(""" INSERT INTO users
            (username,password,name,phone,email)
            VALUES (?,?,?,?,?) """,(username,password,name,phone,email))
        
        conn.commit()

        return True
    
    except :
        return False
    
    

def login_user(username,password):
        
        conn = connect_db()
        curr = conn.cursor()

        curr.execute(""" SELECT *
        FROM users
        WHERE username=?
        AND password=? """,(username,password))

        return curr.fetchone()


def add_person(name,phone,email):
    try : 
        conn = connect_db()
        curr = conn.cursor()

        curr.execute(""" INSERT INTO people
            (name,phone,email)
            VALUES (?,?,?) """,(name,phone,email))
        
        conn.commit()

        return True
    
    except :
        return False

def get_people():
     conn = connect_db()
     curr = conn.cursor()

     curr.execute(""" SELECT *
     FROM people """)
     
     return curr.fetchall()




def delete_person(person_id):
    conn = connect_db()
    curr = conn.cursor()

    curr.execute(""" DELETE FROM people
    WHERE id=? """,(person_id,))

    conn.commit()


def add_file(filename,filepath,filetype):
    conn = connect_db()
    curr = conn.cursor()

    curr.execute(""" INSERT INTO files
            (filename,filepath,filetype)
            VALUES (?,?,?) """,(filename,filepath,filetype))
        
    conn.commit()


