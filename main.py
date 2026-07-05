from fastapi import FastAPI
import sqlite3

app=FastAPI()
conn=sqlite3.connect("students.db",check_same_thread=False)
cursor=conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
id integer primary key autoincrement,
name text,
age int
)
""")
conn.commit()

cursor.execute("""
CREATE TABLE IF NOT EXISTS teachers(
id integer primary key autoincrement,
name text,
age int
)
""")

@app.get("/")
def home():
    return ("message welcome to fastapi")

students=[]

teachers=[]

@app.post("/teachers/{name}")
def add_teachers(name:str, age:int):
    cursor.execute(
        "insert into teachers(name, age) values(?,?)",
        (name,age)
    )
    conn.commit()
    return{
        "message":"teacher added"
               
    }

@app.post("/students/{name}")
def add_students(name:str, age:int):
    cursor.execute(
        "insert into students(name, age) values (?,?)",
        (name, age)
    )
    conn.commit()
    return {
        "message":"student added"
        
    }

@app.get("/students")
def get_students():
    cursor.execute("select * from students")
    students=cursor.fetchall()
    return students

@app.get("/teachers")
def get_teachers():
    cursor.execute("select * from teachers")
    teachers=cursor.fetchall()
    return teachers