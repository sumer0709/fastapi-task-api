import sqlite3

DB_NAME = "tasks.db"


def get_connection():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks(
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        done BOOLEAN NOT NULL
    )
    """)

    cursor.execute("SELECT COUNT(*) FROM tasks")
    count = cursor.fetchone()[0]

    if count == 0:
        cursor.executemany(
            """
            INSERT INTO tasks(title, done)
            VALUES (?, ?)
            """,
            [
                ("Learn FastAPI", False),
                ("Build CRUD API", False),
                ("Learn Swagger", True),
            ],
        )

    conn.commit()
    conn.close()

def get_all_tasks():
    conn=get_connection()
    cursor=conn.cursor()

    cursor.execute("SELECT * FROM tasks")
    rows=cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def get_task_by_id(id : int):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?" , (id,))
    row=cursor.fetchone()
    conn.close()
    if row :
        return dict(row)
    return None

def create_task(title : str):
    conn=get_connection()
    cursor=conn.cursor()
    cursor.execute("""INSERT INTO tasks(title , done) 
    VALUES(? ,?)
    RETURNING *
    """, (title , False))
    row=cursor.fetchone()
    conn.commit()
    return dict(row)
     