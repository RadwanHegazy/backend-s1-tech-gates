from flask import Flask, render_template, request
import sqlite3

sql = sqlite3.connect('tasks.db',check_same_thread=False)
cur = sql.cursor()

cur.execute("CREATE TABLE IF NOT EXISTS tasks(id INTEGER PRIMARY KEY AUTOINCREMENT,name char)")

app = Flask(__name__)

def read_tasks(name='tasks.txt'): 
    rows = cur.execute("SELECT * FROM tasks").fetchall()
    print(rows)
    return rows

def insert_task(task_name) :
    cur.execute("INSERT INTO tasks(name) VALUES (?)",(task_name,))
    sql.commit()

@app.route('/', methods=["GET","POST"])
def list_tasks():
    if request.method == "POST":
        task_name = request.form.get('task_name')
        insert_task(task_name)

    return render_template('list.html', tasks=read_tasks())
