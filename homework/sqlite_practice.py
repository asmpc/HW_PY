import sqlite3

with sqlite3.connect("../sqlite_db/sqlite_practice_readers.db") as con:
    cursor = con.cursor()

    name = "Петров"
    max_age = 25


    query = """
            SELECT name, age  
            FROM readers 
            WHERE name = ? AND age < ? 
            ORDER BY age ASC"""

    print(cursor.execute(query,(name , max_age)).fetchall())

